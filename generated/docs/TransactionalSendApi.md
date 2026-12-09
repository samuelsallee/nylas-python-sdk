# nylas_python_sdk.TransactionalSendApi

All URIs are relative to *https://api.us.nylas.com*

Method | HTTP request | Description
------------- | ------------- | -------------
[**send_transactional_email**](TransactionalSendApi.md#send_transactional_email) | **POST** /v3/domains/{domain_name}/messages/send | Send a transactional email


# **send_transactional_email**
> SendTransactionalEmail200Response send_transactional_email(domain_name, send_transactional_email_request, idempotency_key=idempotency_key)

**Synchronous variant:** `send_transactional_email_sync(...)` — same parameters and return type, but blocks until completion instead of requiring `await`.

Send a transactional email

Sends a message from the specified domain. You can track deliverability (delivered, bounced, complaint, rejected) using [Nylas' notifications](/docs/reference/notifications/#transactional-email-notifications).

The route's `domain_name` value is the verified sender domain. To use a different custom hostname
for link click or message open tracking, provide `tracking_options.domain_name` in the request
body. For example, you can send from `sender.example.com` and track through
`tracking.example.com`. Nylas validates scheduled custom tracking hostnames when you create the
schedule and revalidates them immediately before delivery. If an explicit hostname is no longer
eligible, the send fails without falling back to a Nylas hostname.

If the request includes `send_at`, Nylas schedules the message and returns `202 Accepted` with a
`schedule_id`.

An IAM API key that is bound to an application, workspace, or grant returns a `403` error on this
endpoint.

<div id="admonition-info">💡 <b>Emails landing in spam?</b> Consider <a href="/docs/v3/agent-accounts/domain-warming/">warming up your email domain</a> to improve deliverability.</div>

### Example

* Bearer (NYLAS_API_KEY) Authentication (NYLAS_API_KEY):

```python
import nylas_python_sdk
from nylas_python_sdk.models.send_transactional_email200_response import SendTransactionalEmail200Response
from nylas_python_sdk.models.send_transactional_email_request import SendTransactionalEmailRequest
from nylas_python_sdk.rest import ApiException
from pprint import pprint

# Defining the host is optional and defaults to https://api.us.nylas.com
# See configuration.py for a list of all supported configuration parameters.
configuration = nylas_python_sdk.Configuration(
    host = "https://api.us.nylas.com"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure Bearer authorization (NYLAS_API_KEY): NYLAS_API_KEY
configuration = nylas_python_sdk.Configuration(
    access_token = os.environ["BEARER_TOKEN"]
)

# Enter a context with an instance of the API client
async with nylas_python_sdk.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = nylas_python_sdk.TransactionalSendApi(api_client)
    domain_name = 'sender.example.com' # str | The verified sender domain Nylas will send the message from. This path parameter is separate from `tracking_options.domain_name`, which selects the hostname for link click and message open tracking.
    send_transactional_email_request = nylas_python_sdk.SendTransactionalEmailRequest() # SendTransactionalEmailRequest | 
    idempotency_key = 'f47ac10b-58cc-4372-a567-0e02b2c3d479' # str | A unique, client-generated key (max 256 characters) that lets you safely retry this send request without sending duplicate emails. Nylas caches the response (success or error) for 1 hour, scoped per Nylas application (not per domain -- a key collides across all verified domains under the same application). A retry with the same key and payload returns the cached response with the `Idempotent-Response: true` header set. See [Idempotent send requests](/docs/v3/email/idempotent-send/) for the full retry behavior and error responses. (optional)

    try:
        # Send a transactional email
        api_response = await api_instance.send_transactional_email(domain_name, send_transactional_email_request, idempotency_key=idempotency_key)
        print("The response of TransactionalSendApi->send_transactional_email:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling TransactionalSendApi->send_transactional_email: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **domain_name** | **str**| The verified sender domain Nylas will send the message from. This path parameter is separate from &#x60;tracking_options.domain_name&#x60;, which selects the hostname for link click and message open tracking. | 
 **send_transactional_email_request** | [**SendTransactionalEmailRequest**](SendTransactionalEmailRequest.md)|  | 
 **idempotency_key** | **str**| A unique, client-generated key (max 256 characters) that lets you safely retry this send request without sending duplicate emails. Nylas caches the response (success or error) for 1 hour, scoped per Nylas application (not per domain -- a key collides across all verified domains under the same application). A retry with the same key and payload returns the cached response with the &#x60;Idempotent-Response: true&#x60; header set. See [Idempotent send requests](/docs/v3/email/idempotent-send/) for the full retry behavior and error responses. | [optional] 

### Return type

[**SendTransactionalEmail200Response**](SendTransactionalEmail200Response.md)

### Authorization

[NYLAS_API_KEY](../README.md#NYLAS_API_KEY)

### HTTP request headers

 - **Content-Type**: application/json, multipart/form-data
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | Success. Returns message. |  -  |
**202** | Accepted. Nylas scheduled the message. Returned when the request includes &#x60;send_at&#x60;. The response includes the &#x60;schedule_id&#x60;. |  -  |
**400** | Bad Request |  -  |
**401** | Unauthorized |  -  |
**403** | Forbidden. The API key doesn&#39;t have the &#x60;transactional_emails.send&#x60; permission, the IAM API key&#39;s binding isn&#39;t allowed for this endpoint, or the sender domain is disabled. |  -  |
**409** | Conflict. Returned when an &#x60;Idempotency-Key&#x60; conflicts with an existing entry. |  -  |
**429** | Too Many Requests. You reached the per-second or 24-hour sending limit. |  -  |
**503** | Service Unavailable. Nylas couldn&#39;t validate the sender domain. Retry the request. |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

