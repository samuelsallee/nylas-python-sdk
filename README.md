# Nylas Python SDK

An unofficial, automatically generated Python client for the [Nylas v3 REST API](https://developer.nylas.com/docs/reference/api/).

The SDK is generated directly from Nylas's OpenAPI specification using [openapi-python-client](https://github.com/openapi-generators/openapi-python-client). It does not depend on the official Nylas Python package.

> **Project status:** Initial generation and publication have not yet been verified. The first successful PyPI release is pending.

## Features

- Typed request and response models, including nested models where defined by the specification.
- Synchronous and asynchronous endpoint functions.
- Shared authenticated HTTP client.
- Endpoint modules grouped by OpenAPI tags.
- Automated SDK generation and weekly release checks.

## Installation

After the first successful release, install from PyPI:

```bash
pip install nylas-python-sdk
```

## Usage

Initialize an authenticated client using your Nylas API key:

```python
import os

from nylas_python_sdk import AuthenticatedClient

client = AuthenticatedClient(
    base_url="https://api.us.nylas.com",
    token=os.environ["NYLAS_API_KEY"],
)
```

For EU applications, use `https://api.eu.nylas.com` instead.

The generated package exposes endpoint modules under `nylas_python_sdk.api` and model classes under `nylas_python_sdk.models`. Exact endpoint and model names depend on the upstream specification. Endpoint coverage and model types remain to be validated against the first generated build.

## Generate locally

Use Python 3.12 (the version used by CI). From the repository root:

```bash
python -m pip install -r requirements-codegen.txt

curl --fail --location https://developer.nylas.com/openapi.yaml \
  --output nylas-api.yaml

openapi-python-client generate \
  --path nylas-api.yaml \
  --config openapi-config.yaml \
  --output-path generated \
  --overwrite --fail-on-warning

python -m pip install ./generated
```

The generated package is written to `generated/`. The upstream specification is available as [YAML](https://developer.nylas.com/openapi.yaml) or [JSON](https://developer.nylas.com/openapi.json).

## Automated releases

The [GitHub Actions workflow](.github/workflows/publish.yml) supports three modes:

| Trigger | Behavior |
| --- | --- |
| Weekly schedule | Generate from the latest specification; publish if new endpoint functions are present. |
| Manual run | Generate and validate the package without publishing. |
| Published GitHub release | Generate, validate and publish using the release tag as the version. |

The weekly check runs on Mondays at 02:17 UTC. It compares generated endpoint function names with those in the latest published PyPI wheel, without executing the old package. The first release is version `0.1.0`; subsequent scheduled releases increment the patch version.

Changes to existing functions or models alone do not currently trigger a weekly release. Generation warnings stop the build. The specification used for each successful generation is preserved as a workflow artifact.

GitHub may disable scheduled workflows after 60 days of inactivity in a public repository.

## Maintainer setup

Configure [PyPI Trusted Publishing](https://pypi.org/manage/account/publishing/) before the first release:

| Field | Value |
| --- | --- |
| PyPI project | `nylas-python-sdk` |
| GitHub owner | `samuelsallee` |
| Repository | `nylas-python-sdk` |
| Workflow filename | `publish.yml` |
| Environment | `pypi` |

No permanent PyPI token is required. Configure the GitHub environment to allow trusted releases from the intended branches and tags.

Run the workflow manually from the [Actions tab](https://github.com/samuelsallee/nylas-python-sdk/actions) to verify generation and packaging before publishing.

## About

Maintained by [Samuel Sallee](https://github.com/samuelsallee). This independent project is not affiliated with or endorsed by Nylas.
