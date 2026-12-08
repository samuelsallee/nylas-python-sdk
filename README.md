# Nylas Python SDK (unofficial)

Independent, function-based wrappers for the Nylas v3 REST API. The official Nylas Python SDK is not required or imported. The only runtime dependency is `requests`.

## Setup

```sh
python -m pip install -r requirements.txt
```

## Example

```python
import os
from nylas_api import list_messages

result = list_messages(
    os.environ["NYLAS_API_KEY"],
    os.environ["NYLAS_GRANT_ID"],
    params={"limit": 10, "unread": True},
)
print(result)
```

Pass `region="eu"` for an EU application. Responses retain their API envelope and pagination cursor. HTTP errors raise `requests.HTTPError`; inspect `exc.response` for the original error. There are no automatic retries, including for send requests.

Current coverage: list, get, send, update, and delete messages, with a generic `api_request` helper for other JSON endpoints. Multipart uploads and dedicated wrappers for other resources are not yet implemented.

Keep API keys outside source code. See the [official REST API reference](https://developer.nylas.com/docs/reference/api/).

## Tests

```sh
python -m unittest discover -s tests
```
