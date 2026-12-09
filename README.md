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

python scripts/normalize_spec.py nylas-api.yaml normalized-api.yaml

openapi-python-client generate \
  --path normalized-api.yaml \
  --config openapi-config.yaml \
  --output-path generated \
  --overwrite --fail-on-warning

python -m pip install ./generated
```

The generated package is written to `generated/`. The upstream specification is available as [YAML](https://developer.nylas.com/openapi.yaml) or [JSON](https://developer.nylas.com/openapi.json).

## Automated releases

The generated Python source, package metadata and exact upstream specification are committed to the repository. PyPI is built from that committed source, not from a fresh generation.

| Workflow | Trigger | Behavior |
| --- | --- | --- |
| [Generate SDK update](.github/workflows/generate.yml) | Weekly or manual | Download the current specification, regenerate, compare endpoint functions against main, validate the candidate and open a staging pull request if new functions exist. |
| [Build and publish to PyPI](.github/workflows/publish.yml) | Merge generated changes to main | Build the committed SDK and publish its version using Trusted Publishing. |
| Build and publish to PyPI | Manual | Build only by default; select the publish input explicitly to retry a failed publication. |

The weekly check runs on Mondays at 02:17 UTC. The first candidate is version `0.1.0`; subsequent candidates increment the version committed to main. New functions trigger a staging pull request. Changes to existing functions or models alone do not currently trigger a release. Before generation, a deterministic normalization step assigns distinct model titles to avoid collisions between upstream schemas. Original schema constraints and references are retained. Generation warnings block the candidate; diagnostic artifacts preserve the original and normalized inputs.

A maintainer reviews and merges each generated pull request. No generation job pushes directly to main. A successful publication corresponds to the generated source at the triggering main commit; a failed or pending publication can temporarily leave main ahead of PyPI.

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

No permanent PyPI token is required. Configure the GitHub `pypi` environment to allow only the main branch. In Settings → Actions → General, enable **Allow GitHub Actions to create and approve pull requests**; the generation workflow creates PRs but does not approve or merge them. Protect main against unauthorized pushes.

Run **Generate SDK update** manually from the [Actions tab](https://github.com/samuelsallee/nylas-python-sdk/actions) to create the first candidate. Review and merge the resulting pull request to trigger publishing. If uploading fails, rerun the failed publishing job or manually select the publish input after addressing the error.

## About

Maintained by [Samuel Sallee](https://github.com/samuelsallee). This independent project is not affiliated with or endorsed by Nylas.
