# nylas_python_sdk.SmartComposeApi

All URIs are relative to *https://api.us.nylas.com*

Method | HTTP request | Description
------------- | ------------- | -------------
[**post_smart_compose**](SmartComposeApi.md#post_smart_compose) | **POST** /v3/grants/{grant_id}/messages/smart-compose | Compose a message
[**post_smart_compose_reply**](SmartComposeApi.md#post_smart_compose_reply) | **POST** /v3/grants/{grant_id}/messages/{message_id}/smart-compose | Compose a reply


# **post_smart_compose**
> InlineObject37 post_smart_compose(grant_id, smart_compose)

**Synchronous variant:** `post_smart_compose_sync(...)` — same parameters and return type, but blocks until completion instead of requiring `await`.

Compose a message

Generates a message based on a prompt. Agent Account grants aren't supported, and the request returns a `404` error.

### Example

* Bearer (NYLAS_ACCESS_TOKEN) Authentication (ACCESS_TOKEN):
* Bearer (NYLAS_API_KEY) Authentication (NYLAS_API_KEY):

```python
import nylas_python_sdk
from nylas_python_sdk.models.inline_object37 import InlineObject37
from nylas_python_sdk.models.smart_compose import SmartCompose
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

# Configure Bearer authorization (NYLAS_ACCESS_TOKEN): ACCESS_TOKEN
configuration = nylas_python_sdk.Configuration(
    access_token = os.environ["BEARER_TOKEN"]
)

# Configure Bearer authorization (NYLAS_API_KEY): NYLAS_API_KEY
configuration = nylas_python_sdk.Configuration(
    access_token = os.environ["BEARER_TOKEN"]
)

# Enter a context with an instance of the API client
async with nylas_python_sdk.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = nylas_python_sdk.SmartComposeApi(api_client)
    grant_id = 'grant_id_example' # str | ID of the grant to access. Use `/me/` to refer to the grant associated with an access token.
    smart_compose = nylas_python_sdk.SmartCompose() # SmartCompose | 

    try:
        # Compose a message
        api_response = await api_instance.post_smart_compose(grant_id, smart_compose)
        print("The response of SmartComposeApi->post_smart_compose:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling SmartComposeApi->post_smart_compose: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **grant_id** | **str**| ID of the grant to access. Use &#x60;/me/&#x60; to refer to the grant associated with an access token. | 
 **smart_compose** | [**SmartCompose**](SmartCompose.md)|  | 

### Return type

[**InlineObject37**](InlineObject37.md)

### Authorization

[ACCESS_TOKEN](../README.md#ACCESS_TOKEN), [NYLAS_API_KEY](../README.md#NYLAS_API_KEY)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json, text/event-stream

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | Returns a suggestion for a message |  -  |
**400** | Bad Request |  -  |
**401** | Unauthorized |  -  |
**403** | Forbidden |  -  |
**404** | Not Found |  -  |
**422** | Validation Error |  -  |
**500** | Unexpected Error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **post_smart_compose_reply**
> InlineObject37 post_smart_compose_reply(grant_id, message_id, smart_compose)

**Synchronous variant:** `post_smart_compose_reply_sync(...)` — same parameters and return type, but blocks until completion instead of requiring `await`.

Compose a reply

Generates a reply to the specified message based on a prompt. Agent Account grants aren't supported, and the request returns a `404` error.

### Example

* Bearer (NYLAS_ACCESS_TOKEN) Authentication (ACCESS_TOKEN):
* Bearer (NYLAS_API_KEY) Authentication (NYLAS_API_KEY):

```python
import nylas_python_sdk
from nylas_python_sdk.models.inline_object37 import InlineObject37
from nylas_python_sdk.models.smart_compose import SmartCompose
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

# Configure Bearer authorization (NYLAS_ACCESS_TOKEN): ACCESS_TOKEN
configuration = nylas_python_sdk.Configuration(
    access_token = os.environ["BEARER_TOKEN"]
)

# Configure Bearer authorization (NYLAS_API_KEY): NYLAS_API_KEY
configuration = nylas_python_sdk.Configuration(
    access_token = os.environ["BEARER_TOKEN"]
)

# Enter a context with an instance of the API client
async with nylas_python_sdk.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = nylas_python_sdk.SmartComposeApi(api_client)
    grant_id = 'grant_id_example' # str | ID of the grant to access. Use `/me/` to refer to the grant associated with an access token.
    message_id = 'message_id_example' # str | ID of the message to access. Nylas recommends you URL-encode this field, or you might receive a [`404` error](/docs/api/errors/400-response/) if the ID contains special characters (for example, `#`).
    smart_compose = nylas_python_sdk.SmartCompose() # SmartCompose | 

    try:
        # Compose a reply
        api_response = await api_instance.post_smart_compose_reply(grant_id, message_id, smart_compose)
        print("The response of SmartComposeApi->post_smart_compose_reply:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling SmartComposeApi->post_smart_compose_reply: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **grant_id** | **str**| ID of the grant to access. Use &#x60;/me/&#x60; to refer to the grant associated with an access token. | 
 **message_id** | **str**| ID of the message to access. Nylas recommends you URL-encode this field, or you might receive a [&#x60;404&#x60; error](/docs/api/errors/400-response/) if the ID contains special characters (for example, &#x60;#&#x60;). | 
 **smart_compose** | [**SmartCompose**](SmartCompose.md)|  | 

### Return type

[**InlineObject37**](InlineObject37.md)

### Authorization

[ACCESS_TOKEN](../README.md#ACCESS_TOKEN), [NYLAS_API_KEY](../README.md#NYLAS_API_KEY)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json, text/event-stream

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | Returns a suggestion for a message |  -  |
**400** | Bad Request |  -  |
**401** | Unauthorized |  -  |
**403** | Forbidden |  -  |
**404** | Not Found |  -  |
**422** | Validation Error |  -  |
**500** | Unexpected Error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

