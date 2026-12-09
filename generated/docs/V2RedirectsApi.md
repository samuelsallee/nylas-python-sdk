# nylas_python_sdk.V2RedirectsApi

All URIs are relative to *https://api.us.nylas.com*

Method | HTTP request | Description
------------- | ------------- | -------------
[**v2_redirect**](V2RedirectsApi.md#v2_redirect) | **GET** /v3/scheduling/should-redirect/{v2_scheduler_slug} | Redirect v2 Scheduling Page


# **v2_redirect**
> InlineObject98 v2_redirect(v2_scheduler_slug)

**Synchronous variant:** `v2_redirect_sync(...)` — same parameters and return type, but blocks until completion instead of requiring `await`.

Redirect v2 Scheduling Page

Redirects an existing v2 Scheduling Page to a v3 URL.

### Example

* Bearer (NYLAS_API_KEY) Authentication (NYLAS_API_KEY):

```python
import nylas_python_sdk
from nylas_python_sdk.models.inline_object98 import InlineObject98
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
    api_instance = nylas_python_sdk.V2RedirectsApi(api_client)
    v2_scheduler_slug = 'v2_scheduler_slug_example' # str | The slug for the v2 Scheduling Page to redirect to v3.

    try:
        # Redirect v2 Scheduling Page
        api_response = await api_instance.v2_redirect(v2_scheduler_slug)
        print("The response of V2RedirectsApi->v2_redirect:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling V2RedirectsApi->v2_redirect: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **v2_scheduler_slug** | **str**| The slug for the v2 Scheduling Page to redirect to v3. | 

### Return type

[**InlineObject98**](InlineObject98.md)

### Authorization

[NYLAS_API_KEY](../README.md#NYLAS_API_KEY)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | Redirect slug to v3 |  -  |
**400** | Bad Request |  -  |
**401** | Unauthorized |  -  |
**429** | Rate limited. The provider or Nylas throttled the request. If a provider throttles a request and says how long to wait, the &#x60;Retry-After&#x60; header gives that number of seconds. When the header is missing, retry with exponential backoff. See [429 rate limit errors by provider](/docs/api/errors/400-response/#429-rate-limit-errors-by-provider). |  * Retry-After - The number of seconds to wait before retrying, rounded up. Present only when the provider, or Nylas for an Agent Account send, said how long to wait. <br>  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

