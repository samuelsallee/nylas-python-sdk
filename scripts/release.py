"""Decide whether a generated SDK adds endpoint functions to the PyPI release."""
import ast
import hashlib
import io
import json
import os
from pathlib import Path
from urllib.error import HTTPError
from urllib.request import urlopen
from urllib.parse import urlparse
from zipfile import ZipFile

from packaging.version import Version
import yaml

PROJECT = "nylas-python-sdk"
PACKAGE = "nylas_python_sdk"
ENDPOINT_FUNCTIONS = {"sync", "sync_detailed", "asyncio", "asyncio_detailed"}


def published_metadata():
    try:
        with urlopen(f"https://pypi.org/pypi/{PROJECT}/json", timeout=30) as response:
            return json.load(response)
    except HTTPError as exc:
        if exc.code == 404:
            return None
        raise


def endpoints(files):
    result = set()
    for name, source in files:
        if not name.startswith(f"{PACKAGE}/api/") or not name.endswith(".py"):
            continue
        if name.endswith("/__init__.py"):
            continue
        functions = {
            node.name for node in ast.parse(source, filename=name).body
            if isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef))
        }
        result.update(f"{name[:-3].replace('/', '.')}.{fn}"
                      for fn in functions & ENDPOINT_FUNCTIONS)
    if not result:
        raise RuntimeError("No generated endpoint functions found")
    return result


def baseline(metadata):
    if metadata is None:
        return set()
    wheels = [item for item in metadata["urls"]
              if item["packagetype"] == "bdist_wheel" and not item["yanked"]]
    if not wheels:
        raise RuntimeError("Latest PyPI release has no usable wheel")
    wheel = wheels[0]
    url = urlparse(wheel["url"])
    if url.scheme != "https" or url.hostname != "files.pythonhosted.org":
        raise RuntimeError("Unexpected wheel host")
    with urlopen(wheel["url"], timeout=60) as response:
        content = response.read()
    if hashlib.sha256(content).hexdigest() != wheel["digests"]["sha256"]:
        raise RuntimeError("Published wheel digest mismatch")
    with ZipFile(io.BytesIO(content)) as archive:
        return endpoints((name, archive.read(name)) for name in archive.namelist()
                         if name.startswith(f"{PACKAGE}/api/") and name.endswith(".py"))


def prepare():
    config = yaml.safe_load(Path("openapi-config.yaml").read_text())
    tag = os.environ.get("RELEASE_TAG")
    if os.environ["GITHUB_EVENT_NAME"] == "schedule":
        metadata = published_metadata()
        previous = baseline(metadata)
        Path("published-endpoints.json").write_text(json.dumps(sorted(previous)))
        if metadata is not None:
            current = Version(metadata["info"]["version"])
            if current.is_prerelease or current.is_devrelease or current.epoch:
                raise RuntimeError("Expected a stable release version without an epoch")
            config["package_version_override"] = (
                f"{current.major}.{current.minor}.{current.micro + 1}"
            )
        else:
            config["package_version_override"] = "0.1.0"
    elif tag:
        config["package_version_override"] = str(Version(tag.removeprefix("v")))
    Path("release-config.yaml").write_text(yaml.safe_dump(config))
    print("Candidate version:", config["package_version_override"])


def compare():
    root = Path("generated")
    current = endpoints((path.relative_to(root).as_posix(), path.read_bytes())
                        for path in (root / PACKAGE / "api").rglob("*.py"))
    scheduled = os.environ["GITHUB_EVENT_NAME"] == "schedule"
    if scheduled:
        previous = set(json.loads(Path("published-endpoints.json").read_text()))
        added = current - previous
        removed = previous - current
        print(f"Added functions: {len(added)}; removed functions: {len(removed)}")
        for item in sorted(added):
            print("+", item)
        for item in sorted(removed):
            print("-", item)
        should_build = bool(added)
    else:
        should_build = True
    with open(os.environ["GITHUB_OUTPUT"], "a") as output:
        output.write(f"should_build={str(should_build).lower()}\n")


if __name__ == "__main__":
    import sys
    {"prepare": prepare, "compare": compare}[sys.argv[1]]()
