#!/usr/bin/env bash
set -euo pipefail

version="${1:?Specify a package version}"
rm -rf generated
openapi-generator-cli generate -i nylas-api.yaml -g python -o generated \
  --additional-properties="packageName=nylas_python_sdk,projectName=nylas-python-sdk,packageVersion=$version,library=httpx,supportHttpxSync=true,disallowAdditionalPropertiesIfNotPresent=false" \
  --global-property apiTests=false,modelTests=false
printf '%s\n' "$version" > generated/SDK_VERSION
