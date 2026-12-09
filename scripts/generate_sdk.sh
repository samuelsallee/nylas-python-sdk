#!/usr/bin/env bash
set -euo pipefail

version="${1:?Specify a package version}"
# Keep the official spec intact; shorten only the global documentation text
# copied into every generated module. All operation and schema data is unchanged.
work="$(mktemp -d)"
trap 'rm -rf "$work"' EXIT
python -c 'import sys, yaml; from pathlib import Path; doc = yaml.safe_load(Path("nylas-api.yaml").read_text()); doc["info"]["description"] = "Nylas v3 REST API. See https://developer.nylas.com/docs/reference/api/."; Path(sys.argv[1]).write_text(yaml.safe_dump(doc, sort_keys=False))' "$work/openapi.yaml"
rm -rf generated
openapi-generator-cli generate -i "$work/openapi.yaml" -g python -o generated \
  --additional-properties="packageName=nylas_python_sdk,projectName=nylas-python-sdk,packageVersion=$version,library=httpx,supportHttpxSync=true,disallowAdditionalPropertiesIfNotPresent=false" \
  --inline-schema-options SKIP_SCHEMA_REUSE=false \
  --global-property apiTests=false,modelTests=false,apiDocs=false,modelDocs=false
printf '%s\n' "$version" > generated/SDK_VERSION

# Discard standalone generator scaffolding; this repository owns CI and releases.
rm -rf generated/.github \
  generated/.gitignore \
  generated/.gitlab-ci.yml \
  generated/.openapi-generator-ignore \
  generated/.openapi-generator \
  generated/.travis.yml \
  generated/docs \
  generated/git_push.sh \
  generated/setup.cfg \
  generated/test-requirements.txt \
  generated/tox.ini
cat > generated/README.md <<'EOF'
# Nylas Python SDK

Unofficial Python client for the Nylas v3 API, generated using OpenAPI Generator.

Install with `pip install nylas-python-sdk`.

The package provides `ApiClient`, `Configuration`, API classes and Pydantic models.

- [Project and usage instructions](https://github.com/samuelsallee/nylas-python-sdk)
- [Nylas API reference](https://developer.nylas.com/docs/reference/api/)

This independent project is not affiliated with or endorsed by Nylas.
EOF
