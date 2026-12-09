"""Normalize model names without changing the upstream schema constraints."""
import hashlib
import re
import sys
from copy import deepcopy
from pathlib import Path

import yaml

METHODS = {"get", "put", "post", "delete", "options", "head", "patch", "trace"}


def pascal(value):
    parts = re.findall(r"[A-Za-z0-9]+", str(value))
    return "".join(p[:1].upper() + p[1:] for p in parts)


def normalize(source):
    doc = deepcopy(source)
    components = doc.setdefault("components", {})
    schemas = components.setdefault("schemas", {})
    used = set()

    def unique(parts):
        name = "".join(pascal(part) for part in parts) or "Model"
        if not name[0].isalpha():
            name = "Model" + name
        if name.lower() in used:
            name += "X" + hashlib.sha256(repr(parts).encode()).hexdigest()[:12]
        if name.lower() in used:
            raise ValueError(f"Duplicate model name at {parts}")
        used.add(name.lower())
        return name

    def name_schema(schema, parts, root=False):
        if not isinstance(schema, dict):
            return
        if "$ref" not in schema and (
            root or schema.get("type") == "object" or "properties" in schema
            or "additionalProperties" in schema or "enum" in schema
            or "allOf" in schema or "title" in schema
        ):
            schema["title"] = unique(parts)
        for keyword in ("properties", "patternProperties", "$defs", "dependentSchemas"):
            for key, child in sorted(schema.get(keyword, {}).items()):
                name_schema(child, (*parts, keyword, key))
        for keyword in ("items", "additionalProperties", "not", "contains", "if", "then", "else"):
            name_schema(schema.get(keyword), (*parts, keyword))
        for keyword in ("allOf", "anyOf", "oneOf", "prefixItems"):
            for index, child in enumerate(schema.get(keyword, [])):
                name_schema(child, (*parts, keyword, str(index)))

    # Component keys remain unchanged; only display titles change.
    for key, schema in sorted(schemas.items()):
        name_schema(schema, (key,), root=True)

    def visit_media(content, parts):
        for media, entry in sorted(content.items()):
            if not isinstance(entry, dict):
                continue
            schema = entry.get("schema")
            if not isinstance(schema, dict):
                continue
            # Assign independent names to inline response schemas, including
            # HTTP status and content type, rather than reusing "Error".
            name_schema(schema, (*parts, media))

    def visit_parameter(param, parts):
        if isinstance(param, dict):
            name_schema(param.get("schema"), parts)
            visit_media(param.get("content", {}), parts)

    def visit_response(response, parts):
        if isinstance(response, dict):
            visit_media(response.get("content", {}), parts)
            for key, header in sorted(response.get("headers", {}).items()):
                visit_parameter(header, (*parts, "Header", key))

    for key, response in sorted(components.get("responses", {}).items()):
        visit_response(response, ("SharedResponse", key))
    for key, body in sorted(components.get("requestBodies", {}).items()):
        visit_media(body.get("content", {}), ("SharedRequest", key))
    for key, param in sorted(components.get("parameters", {}).items()):
        visit_parameter(param, ("SharedParameter", key))

    for path, item in sorted(doc.get("paths", {}).items()):
        if not isinstance(item, dict):
            continue
        for index, param in enumerate(item.get("parameters", [])):
            visit_parameter(param, ("Path", path, "Parameter", str(index)))
        for method, operation in sorted(item.items()):
            if method not in METHODS or not isinstance(operation, dict):
                continue
            prefix = (operation.get("operationId") or f"{method} {path}",)
            for status, response in sorted(operation.get("responses", {}).items(), key=lambda x: str(x[0])):
                visit_response(response, (*prefix, "Response", str(status)))
            body = operation.get("requestBody", {})
            visit_media(body.get("content", {}), (*prefix, "Request"))
            for index, param in enumerate(operation.get("parameters", [])):
                visit_parameter(param, (*prefix, "Parameter", str(index)))
    return doc


if __name__ == "__main__":
    source, target = map(Path, sys.argv[1:])
    doc = yaml.safe_load(source.read_text())
    if not isinstance(doc, dict) or not doc.get("openapi") or not doc.get("paths"):
        raise ValueError("Expected an OpenAPI document with paths")
    target.write_text(yaml.safe_dump(normalize(doc), sort_keys=False))
