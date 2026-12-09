"""Compare generated endpoint functions to the SDK committed to main."""
import ast
import json
import os
from pathlib import Path
import sys
import tomllib

from packaging.version import Version
import yaml

ROOT = Path("generated")
PACKAGE = "nylas_python_sdk"
FUNCTIONS = {"sync", "sync_detailed", "asyncio", "asyncio_detailed"}


def endpoints(root):
    result = set()
    for path in (root / PACKAGE / "api").rglob("*.py"):
        if path.name == "__init__.py":
            continue
        names = {node.name for node in ast.parse(path.read_bytes()).body
                 if isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef))}
        module = path.relative_to(root).with_suffix("").as_posix().replace("/", ".")
        result.update(f"{module}.{name}" for name in names & FUNCTIONS)
    if not result:
        raise RuntimeError("No generated endpoint functions found")
    return result


def prepare():
    config = yaml.safe_load(Path("openapi-config.yaml").read_text())
    previous = set()
    if ROOT.exists():
        previous = endpoints(ROOT)
        metadata = tomllib.loads((ROOT / "pyproject.toml").read_text())
        version = metadata.get("project", {}).get("version")
        if version is None:
            version = metadata["tool"]["poetry"]["version"]
        current = Version(version)
        if current.is_prerelease or current.is_devrelease or current.epoch:
            raise RuntimeError("Expected a stable version without an epoch")
        config["package_version_override"] = (
            f"{current.major}.{current.minor}.{current.micro + 1}"
        )
    Path("previous-endpoints.json").write_text(json.dumps(sorted(previous)))
    Path("release-config.yaml").write_text(yaml.safe_dump(config))
    print("Candidate version:", config["package_version_override"])


def compare():
    previous = set(json.loads(Path("previous-endpoints.json").read_text()))
    current = endpoints(ROOT)
    added, removed = current - previous, previous - current
    for item in sorted(added):
        print("+", item)
    for item in sorted(removed):
        print("-", item)
    print(f"Added: {len(added)}; removed: {len(removed)}")
    with open(os.environ["GITHUB_OUTPUT"], "a") as output:
        output.write(f"should_build={str(bool(added)).lower()}\n")


if __name__ == "__main__":
    {"prepare": prepare, "compare": compare}[sys.argv[1]]()
