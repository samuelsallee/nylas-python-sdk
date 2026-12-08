"""Small, direct wrappers for the Nylas v3 REST API. No official SDK."""

from urllib.parse import quote

import requests


API_URLS = {
    "us": "https://api.us.nylas.com",
    "eu": "https://api.eu.nylas.com",
}


def _query_value(value):
    if isinstance(value, bool):
        return str(value).lower()
    if isinstance(value, (list, tuple)):
        return [_query_value(item) for item in value]
    return value


def api_request(api_key, method, path, *, params=None, data=None,
                region="us", timeout=30):
    """Call a v3 endpoint and return its original JSON response or binary body.

    HTTP errors raise requests.HTTPError; the original response is available
    as exc.response, including its status, headers and error body.
    No retries or automatic pagination are performed.
    """
    if not isinstance(api_key, str) or not api_key.strip():
        raise ValueError("An API key is required")
    if region not in API_URLS:
        raise ValueError("region must be 'us' or 'eu'")
    if not path.startswith("/v3/"):
        raise ValueError("path must start with /v3/")

    response = requests.request(
        method=method,
        url=API_URLS[region] + path,
        headers={"Authorization": f"Bearer {api_key}", "Accept": "application/json"},
        params={key: _query_value(value) for key, value in (params or {}).items()
                if value is not None},
        json=data,
        timeout=timeout,
        allow_redirects=False,
    )
    response.raise_for_status()
    if 300 <= response.status_code < 400:
        raise requests.HTTPError("Unexpected API redirect", response=response)
    if not response.content:
        return None
    content_type = response.headers.get("Content-Type", "").split(";", 1)[0].strip().lower()
    if content_type == "application/json" or content_type.endswith("+json"):
        return response.json()
    return response.content


def _segment(value):
    if not isinstance(value, str) or not value or value in (".", ".."):
        raise ValueError("Resource IDs must be non-empty strings")
    return quote(value, safe="")


def _messages_path(grant_id):
    return f"/v3/grants/{_segment(grant_id)}/messages"


def list_messages(api_key, grant_id, *, params=None, region="us", timeout=30):
    """GET /v3/grants/{grant_id}/messages. Return one page as-is."""
    return api_request(api_key, "GET", _messages_path(grant_id),
                       params=params, region=region, timeout=timeout)


def get_message(api_key, grant_id, message_id, *, params=None, region="us", timeout=30):
    """GET /v3/grants/{grant_id}/messages/{message_id}."""
    return api_request(api_key, "GET", f"{_messages_path(grant_id)}/{_segment(message_id)}",
                       params=params, region=region, timeout=timeout)


def send_message(api_key, grant_id, data, *, region="us", timeout=30):
    """POST /v3/grants/{grant_id}/messages/send with a JSON payload."""
    return api_request(api_key, "POST", f"{_messages_path(grant_id)}/send",
                       data=data, region=region, timeout=timeout)


def update_message(api_key, grant_id, message_id, data, *, region="us", timeout=30):
    """PUT /v3/grants/{grant_id}/messages/{message_id}."""
    return api_request(api_key, "PUT", f"{_messages_path(grant_id)}/{_segment(message_id)}",
                       data=data, region=region, timeout=timeout)


def delete_message(api_key, grant_id, message_id, *, hard_delete=None,
                   region="us", timeout=30):
    """DELETE /v3/grants/{grant_id}/messages/{message_id}."""
    return api_request(api_key, "DELETE", f"{_messages_path(grant_id)}/{_segment(message_id)}",
                       params={"hard_delete": hard_delete}, region=region, timeout=timeout)
