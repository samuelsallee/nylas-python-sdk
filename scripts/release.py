"""Release versioning, endpoint coverage and installed package checks."""
import ast
import json
import os
from pathlib import Path
import sys

ROOT = Path("generated")
PACKAGE = "nylas_python_sdk"
METHODS = {"get", "put", "post", "delete", "options", "head", "patch", "trace"}


def operations(root):
    found = set()
    for path in (root / PACKAGE / "api").rglob("*.py"):
        for call in ast.walk(ast.parse(path.read_bytes(), filename=str(path))):
            if not isinstance(call, ast.Call):
                continue
            if not isinstance(call.func, ast.Attribute) or call.func.attr != "param_serialize":
                continue
            args = {kw.arg: kw.value for kw in call.keywords}
            for index, key in enumerate(("method", "resource_path")):
                if key not in args and len(call.args) > index:
                    args[key] = call.args[index]
            method, resource = args.get("method"), args.get("resource_path")
            if isinstance(method, ast.Constant) and isinstance(resource, ast.Constant):
                found.add((method.value, resource.value))
    if not found:
        raise RuntimeError("No generated HTTP operations found")
    return found


def prepare():
    from packaging.version import Version

    previous = set()
    version = "0.1.0"
    if ROOT.exists():
        previous = operations(ROOT)
        current = Version((ROOT / "SDK_VERSION").read_text().strip())
        if current.is_prerelease or current.is_devrelease or current.epoch:
            raise RuntimeError("Expected a stable version without an epoch")
        version = f"{current.major}.{current.minor}.{current.micro + 1}"
    Path("previous-endpoints.json").write_text(json.dumps(sorted(previous)))
    Path("candidate-version.txt").write_text(version + "\n")
    print("Candidate version:", version)


def verify():
    import yaml

    spec = yaml.safe_load(Path("nylas-api.yaml").read_text())
    expected = {(method.upper(), path)
                for path, item in spec["paths"].items()
                for method in item if method in METHODS}
    current = operations(ROOT)
    print(f"HTTP operations covered: {len(expected & current)}/{len(expected)}")
    if not expected or expected - current or current - expected:
        for method, path in sorted(expected - current):
            print("MISSING", method, path)
        for method, path in sorted(current - expected):
            print("UNEXPECTED", method, path)
        raise RuntimeError("Generated HTTP operations do not match the specification")
    return current


def compare():
    current = verify()
    previous = {tuple(item) for item in json.loads(Path("previous-endpoints.json").read_text())}
    added, removed = current - previous, previous - current
    for item in sorted(added):
        print("+", *item)
    for item in sorted(removed):
        print("-", *item)
    print(f"Added: {len(added)}; removed: {len(removed)}")
    with open(os.environ["GITHUB_OUTPUT"], "a") as output:
        output.write(f"should_build={str(bool(added)).lower()}\n")


def smoke():
    import importlib
    from importlib.metadata import version
    import pkgutil
    import nylas_python_sdk
    from nylas_python_sdk import ApiClient, Configuration
    from pydantic import BaseModel

    expected = (ROOT / "SDK_VERSION").read_text().strip()
    assert version("nylas-python-sdk") == expected, "Unexpected installed version"
    models = set()
    for module in pkgutil.walk_packages(nylas_python_sdk.__path__, nylas_python_sdk.__name__ + "."):
        imported = importlib.import_module(module.name)
        if ".models." in module.name:
            for value in vars(imported).values():
                if isinstance(value, type) and issubclass(value, BaseModel) and value is not BaseModel:
                    models.add(value)
    assert models, "No Pydantic model classes generated"
    print(f"Pydantic model classes: {len(models)}")


if __name__ == "__main__":
    {"prepare": prepare, "compare": compare, "verify": verify, "smoke": smoke}[sys.argv[1]]()
