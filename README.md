# Nylas Python SDK

An unofficial Python client generated directly from the [Nylas v3 OpenAPI specification](https://developer.nylas.com/openapi.yaml) using [OpenAPI Generator](https://github.com/OpenAPITools/openapi-generator). No dependency on the official Nylas Python package.

The initial generator evaluation covered all 245 documented HTTP operations and successfully imported 733 Pydantic model classes. Live API calls and the first PyPI release have not yet been verified.

## Features

- Typed request and response models using Pydantic.
- Generated API classes grouped by OpenAPI tags.
- HTTPX client with synchronous and asynchronous support.
- Automated weekly generation and PyPI publishing after review.

## Installation

After the first successful PyPI release:

```bash
pip install nylas-python-sdk
```

## Usage

The generated package provides `ApiClient` and `Configuration`, API classes under `nylas_python_sdk.api`, and Pydantic models under `nylas_python_sdk.models`.

Browse the generated Python API classes and model definitions under `generated/nylas_python_sdk/`, or consult the [Nylas API reference](https://developer.nylas.com/docs/reference/api/). Authentication and live calls have not yet been tested.

## Generate locally

Use Python 3.12 and Java 17. From the repository root:

```bash
python -m pip install -r requirements-codegen.txt
curl --fail --location https://developer.nylas.com/openapi.yaml --output nylas-api.yaml
bash scripts/generate_sdk.sh 0.1.0
python scripts/release.py verify
python -m pip install ./generated
python scripts/release.py smoke
```

The script replaces the `generated/` directory with newly generated source. The original OpenAPI specification is preserved unchanged. Redundant generated documentation and CI/test scaffolding are discarded; SDK source and packaging files are retained. Generation uses a temporary copy of the specification with only the global documentation description shortened, and enables the generator's built-in inline schema reuse. The committed upstream specification is unchanged.

## Releases

| Workflow | Behavior |
| --- | --- |
| [Generate SDK update](.github/workflows/generate.yml) | Runs weekly (Monday 02:17 UTC), manually, or when generation files change. Generates and validates a candidate, then opens a staging PR if new HTTP operations exist. |
| [Build and publish to PyPI](.github/workflows/publish.yml) | Builds the exact generated code committed to main and publishes via Trusted Publishing. Manual runs are build-only unless publishing is explicitly selected. |

The first version is 0.1.0; subsequent generated updates increment the patch version. Changes only to existing operations or models do not trigger automatic updates. A maintainer reviews and merges generated PRs. Failed uploads can temporarily leave main ahead of PyPI.

Generation checks HTTP operation coverage, Python syntax, package building, installation and model imports. Generator warnings and diagnostics are retained; these checks do not establish full schema fidelity or live API correctness.

## Maintainer setup

Configure [PyPI Trusted Publishing](https://pypi.org/manage/account/publishing/) with:

| Field | Value |
| --- | --- |
| PyPI project | `nylas-python-sdk` |
| GitHub owner | `samuelsallee` |
| Repository | `nylas-python-sdk` |
| Workflow filename | `publish.yml` |
| Environment | `pypi` |

Allow only main to deploy to the pypi environment. Enable GitHub Actions to create pull requests in repository settings. The workflow does not approve or merge them. Run the generation workflow manually to create the first candidate.

GitHub may disable weekly workflows after 60 days of repository inactivity.

## About

Maintained by [Samuel Sallee](https://github.com/samuelsallee). This independent project is not affiliated with or endorsed by Nylas.
