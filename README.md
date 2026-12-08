# Nylas Python SDK

An independent Python client generated from the published Nylas OpenAPI specification. No official Nylas Python SDK dependency and no hand-written endpoint wrappers.

## Generate the client

Requires Python 3.11 or later. Run from the repository root:

```sh
python -m pip install -r requirements-codegen.txt
curl --fail --location https://developer.nylas.com/_spec-files/nylas-api.yaml --output nylas-api.yaml
openapi-python-client generate --path nylas-api.yaml --config openapi-config.yaml --output-path generated --overwrite
```

This generates a package under `generated/`, including the endpoint functions, models, `Client` and `AuthenticatedClient` classes. Inspect generation warnings and verify endpoint coverage before relying on the package. Commit the downloaded specification alongside the generated code to preserve the exact input used.

The generation tool is [openapi-python-client](https://github.com/openapi-generators/openapi-python-client). The API source is [Nylas's published OpenAPI document](https://developer.nylas.com/_spec-files/nylas-api.yaml).

The specification download and generated output have not yet been verified.
