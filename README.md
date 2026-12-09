# Nylas Python SDK

An independent Python client generated from the published Nylas OpenAPI specification. No official Nylas Python SDK dependency and no hand-written endpoint wrappers.

## Generate the client

Requires Python 3.11 or later. Run from the repository root:

```sh
python -m pip install -r requirements-codegen.txt
curl --fail --location https://developer.nylas.com/openapi.yaml --output nylas-api.yaml
openapi-python-client generate --path nylas-api.yaml --config openapi-config.yaml --output-path generated --overwrite
```

This generates a package under `generated/`, including the endpoint functions, models, `Client` and `AuthenticatedClient` classes. Inspect generation warnings and verify endpoint coverage before relying on the package. Commit the downloaded specification alongside the generated code to preserve the exact input used.

The generation tool is [openapi-python-client](https://github.com/openapi-generators/openapi-python-client). The API source is [Nylas's published OpenAPI document](https://developer.nylas.com/openapi.yaml).

The specification download and generated output have not yet been verified.

## Publish to PyPI

The [publishing workflow](.github/workflows/publish.yml) builds the generated SDK on manual runs and builds and publishes on GitHub Release publication. Release tags such as `v0.1.0` determine the package version. Generation warnings fail the build rather than publishing a potentially incomplete client.

Set up [PyPI Trusted Publishing](https://pypi.org/manage/account/publishing/) once, using these values (for a new project, add a pending publisher):

- PyPI project: `nylas-python-sdk`
- Owner: `samuelsallee`
- Repository: `nylas-python-sdk`
- Workflow filename: `publish.yml`
- Environment: `pypi`

No API token is required. Configure the GitHub `pypi` environment with appropriate release protection rules. Run the workflow manually to test the build before creating a release. Commit `nylas-api.yaml` to freeze the generation input; otherwise the workflow downloads the current official specification and saves a copy as a build artifact.
