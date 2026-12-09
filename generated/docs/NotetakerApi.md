# nylas_python_sdk.NotetakerApi

All URIs are relative to *https://api.us.nylas.com*

Method | HTTP request | Description
------------- | ------------- | -------------
[**cancel_notetaker**](NotetakerApi.md#cancel_notetaker) | **DELETE** /v3/grants/{grant_id}/notetakers/{notetaker_id}/cancel | Cancel Notetaker before it joins
[**delete_notetaker**](NotetakerApi.md#delete_notetaker) | **DELETE** /v3/grants/{grant_id}/notetakers/{notetaker_id} | Delete a Notetaker
[**get_all_notetakers**](NotetakerApi.md#get_all_notetakers) | **GET** /v3/grants/{grant_id}/notetakers | Return all Notetakers
[**get_notetaker**](NotetakerApi.md#get_notetaker) | **GET** /v3/grants/{grant_id}/notetakers/{notetaker_id} | Return a Notetaker
[**get_notetaker_history**](NotetakerApi.md#get_notetaker_history) | **GET** /v3/grants/{grant_id}/notetakers/{notetaker_id}/history | Return Notetaker history
[**get_notetaker_media**](NotetakerApi.md#get_notetaker_media) | **GET** /v3/grants/{grant_id}/notetakers/{notetaker_id}/media | Return Notetaker media links
[**invite_notetaker**](NotetakerApi.md#invite_notetaker) | **POST** /v3/grants/{grant_id}/notetakers | Invite Notetaker to meeting
[**post_notetaker_leave**](NotetakerApi.md#post_notetaker_leave) | **POST** /v3/grants/{grant_id}/notetakers/{notetaker_id}/leave | Remove Notetaker from meeting
[**update_notetaker**](NotetakerApi.md#update_notetaker) | **PATCH** /v3/grants/{grant_id}/notetakers/{notetaker_id} | Update scheduled Notetaker


# **cancel_notetaker**
> InlineObject64 cancel_notetaker(grant_id, notetaker_id)

**Synchronous variant:** `cancel_notetaker_sync(...)` — same parameters and return type, but blocks until completion instead of requiring `await`.

Cancel Notetaker before it joins

Cancels a Notetaker while its status is `scheduled`, `connecting`, or `waiting_for_entry`, preventing it from joining the meeting. After you cancel a Notetaker, Nylas removes it, and requests for that Notetaker return a `404` error. After the Notetaker joins the meeting, use the leave endpoint. To permanently delete a Notetaker in any state, use the delete endpoint instead.

### Example

* Bearer (NYLAS_API_KEY) Authentication (NYLAS_API_KEY):

```python
import nylas_python_sdk
from nylas_python_sdk.models.inline_object64 import InlineObject64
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
    api_instance = nylas_python_sdk.NotetakerApi(api_client)
    grant_id = 'grant_id_example' # str | ID of the grant to access.
    notetaker_id = 'notetaker_id_example' # str | ID of the Notetaker bot to access.

    try:
        # Cancel Notetaker before it joins
        api_response = await api_instance.cancel_notetaker(grant_id, notetaker_id)
        print("The response of NotetakerApi->cancel_notetaker:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling NotetakerApi->cancel_notetaker: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **grant_id** | **str**| ID of the grant to access. | 
 **notetaker_id** | **str**| ID of the Notetaker bot to access. | 

### Return type

[**InlineObject64**](InlineObject64.md)

### Authorization

[NYLAS_API_KEY](../README.md#NYLAS_API_KEY)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | OK |  -  |
**401** | Unauthorized |  -  |
**403** | Forbidden. The API key doesn&#39;t have the permission that this endpoint requires. |  -  |
**404** | Not Found |  -  |
**409** | Conflict |  -  |
**429** | Rate limited. The provider or Nylas throttled the request. If a provider throttles a request and says how long to wait, the &#x60;Retry-After&#x60; header gives that number of seconds. When the header is missing, retry with exponential backoff. See [429 rate limit errors by provider](/docs/api/errors/400-response/#429-rate-limit-errors-by-provider). |  * Retry-After - The number of seconds to wait before retrying, rounded up. Present only when the provider, or Nylas for an Agent Account send, said how long to wait. <br>  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **delete_notetaker**
> InlineObject64 delete_notetaker(grant_id, notetaker_id)

**Synchronous variant:** `delete_notetaker_sync(...)` — same parameters and return type, but blocks until completion instead of requiring `await`.

Delete a Notetaker

Permanently deletes the specified Notetaker and all associated data, including any recordings, transcripts, thumbnails, summaries, and action items. This works regardless of the Notetaker's current state — scheduled, active, or completed. This is a hard delete and cannot be undone. Once deleted, Nylas cannot recover the Notetaker or any of its data.

### Example

* Bearer (NYLAS_API_KEY) Authentication (NYLAS_API_KEY):

```python
import nylas_python_sdk
from nylas_python_sdk.models.inline_object64 import InlineObject64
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
    api_instance = nylas_python_sdk.NotetakerApi(api_client)
    grant_id = 'nyla@example.com' # str | ID of the grant to access. You can also use the email address associated with the grant, or use `/me/` to refer to the grant associated with an access token.
    notetaker_id = '71c807752c744ad0902f64d43e6cc399' # str | ID of the Notetaker bot to access.

    try:
        # Delete a Notetaker
        api_response = await api_instance.delete_notetaker(grant_id, notetaker_id)
        print("The response of NotetakerApi->delete_notetaker:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling NotetakerApi->delete_notetaker: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **grant_id** | **str**| ID of the grant to access. You can also use the email address associated with the grant, or use &#x60;/me/&#x60; to refer to the grant associated with an access token. | 
 **notetaker_id** | **str**| ID of the Notetaker bot to access. | 

### Return type

[**InlineObject64**](InlineObject64.md)

### Authorization

[NYLAS_API_KEY](../README.md#NYLAS_API_KEY)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | OK |  -  |
**401** | Unauthorized |  -  |
**403** | Forbidden. The API key doesn&#39;t have the permission that this endpoint requires. |  -  |
**404** | Not Found |  -  |
**429** | Rate limited. The provider or Nylas throttled the request. If a provider throttles a request and says how long to wait, the &#x60;Retry-After&#x60; header gives that number of seconds. When the header is missing, retry with exponential backoff. See [429 rate limit errors by provider](/docs/api/errors/400-response/#429-rate-limit-errors-by-provider). |  * Retry-After - The number of seconds to wait before retrying, rounded up. Present only when the provider, or Nylas for an Agent Account send, said how long to wait. <br>  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **get_all_notetakers**
> InlineObject62 get_all_notetakers(grant_id, join_time_start=join_time_start, join_time_end=join_time_end, limit=limit, order_by=order_by, order_direction=order_direction, state=state, page_token=page_token, prev_page_token=prev_page_token)

**Synchronous variant:** `get_all_notetakers_sync(...)` — same parameters and return type, but blocks until completion instead of requiring `await`.

Return all Notetakers

Returns a list of all Notetaker bots.

### Example

* Bearer (NYLAS_API_KEY) Authentication (NYLAS_API_KEY):

```python
import nylas_python_sdk
from nylas_python_sdk.models.inline_object62 import InlineObject62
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
    api_instance = nylas_python_sdk.NotetakerApi(api_client)
    grant_id = 'nyla@example.com' # str | ID of the grant to access. You can also use the email address associated with the grant, or use `/me/` to refer to the grant associated with an access token.
    join_time_start = 56 # int | Filter for Notetaker bots that have join times that start at or after a specific time, in Unix timestamp format. (optional)
    join_time_end = 56 # int | Filter for Notetaker bots that have join times that end at or are before a specific time, in Unix timestamp format. (optional)
    limit = 50 # int | The maximum number of objects to return. See [Pagination](/docs/reference/api/#pagination) for more information. (optional) (default to 50)
    order_by = 'created_at' # str | The field to order the Notetaker bots by. (optional) (default to 'created_at')
    order_direction = 'asc' # str | The direction to order the Notetaker bots by. (optional) (default to 'asc')
    state = 'state_example' # str | Filter for Notetaker bots with the specified meeting state. To filter for more than one state, repeat the parameter. (optional)
    page_token = 'page_token_example' # str | An identifier that specifies which page of data to return. You can get this value from the `next_cursor` response field. See [Pagination](/docs/reference/api/#pagination) for more information. (optional)
    prev_page_token = 'prev_page_token_example' # str | An identifier that specifies which page of data to return. You can get this value from the `prev_cursor` response field. See [Pagination](/docs/reference/api/#pagination) for more information. (optional)

    try:
        # Return all Notetakers
        api_response = await api_instance.get_all_notetakers(grant_id, join_time_start=join_time_start, join_time_end=join_time_end, limit=limit, order_by=order_by, order_direction=order_direction, state=state, page_token=page_token, prev_page_token=prev_page_token)
        print("The response of NotetakerApi->get_all_notetakers:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling NotetakerApi->get_all_notetakers: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **grant_id** | **str**| ID of the grant to access. You can also use the email address associated with the grant, or use &#x60;/me/&#x60; to refer to the grant associated with an access token. | 
 **join_time_start** | **int**| Filter for Notetaker bots that have join times that start at or after a specific time, in Unix timestamp format. | [optional] 
 **join_time_end** | **int**| Filter for Notetaker bots that have join times that end at or are before a specific time, in Unix timestamp format. | [optional] 
 **limit** | **int**| The maximum number of objects to return. See [Pagination](/docs/reference/api/#pagination) for more information. | [optional] [default to 50]
 **order_by** | **str**| The field to order the Notetaker bots by. | [optional] [default to &#39;created_at&#39;]
 **order_direction** | **str**| The direction to order the Notetaker bots by. | [optional] [default to &#39;asc&#39;]
 **state** | **str**| Filter for Notetaker bots with the specified meeting state. To filter for more than one state, repeat the parameter. | [optional] 
 **page_token** | **str**| An identifier that specifies which page of data to return. You can get this value from the &#x60;next_cursor&#x60; response field. See [Pagination](/docs/reference/api/#pagination) for more information. | [optional] 
 **prev_page_token** | **str**| An identifier that specifies which page of data to return. You can get this value from the &#x60;prev_cursor&#x60; response field. See [Pagination](/docs/reference/api/#pagination) for more information. | [optional] 

### Return type

[**InlineObject62**](InlineObject62.md)

### Authorization

[NYLAS_API_KEY](../README.md#NYLAS_API_KEY)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | Success. Returns list of Notetaker bots. |  -  |
**400** | Bad Request |  -  |
**401** | Unauthorized |  -  |
**403** | Forbidden. The API key doesn&#39;t have the permission that this endpoint requires. |  -  |
**429** | Rate limited. The provider or Nylas throttled the request. If a provider throttles a request and says how long to wait, the &#x60;Retry-After&#x60; header gives that number of seconds. When the header is missing, retry with exponential backoff. See [429 rate limit errors by provider](/docs/api/errors/400-response/#429-rate-limit-errors-by-provider). |  * Retry-After - The number of seconds to wait before retrying, rounded up. Present only when the provider, or Nylas for an Agent Account send, said how long to wait. <br>  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **get_notetaker**
> InlineObject63 get_notetaker(grant_id, notetaker_id, config_details=config_details)

**Synchronous variant:** `get_notetaker_sync(...)` — same parameters and return type, but blocks until completion instead of requiring `await`.

Return a Notetaker

Returns the specified Notetaker bot and its details.

### Example

* Bearer (NYLAS_API_KEY) Authentication (NYLAS_API_KEY):

```python
import nylas_python_sdk
from nylas_python_sdk.models.inline_object63 import InlineObject63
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
    api_instance = nylas_python_sdk.NotetakerApi(api_client)
    grant_id = 'nyla@example.com' # str | ID of the grant to access. You can also use the email address associated with the grant, or use `/me/` to refer to the grant associated with an access token.
    notetaker_id = '71c807752c744ad0902f64d43e6cc399' # str | ID of the Notetaker bot to access.
    config_details = True # bool | When `true`, the response includes `config_resolution`, which shows the configuration that each of the Notetaker's settings comes from. The value must be `true` or `false`. Any other value returns `400 Bad Request`. (optional)

    try:
        # Return a Notetaker
        api_response = await api_instance.get_notetaker(grant_id, notetaker_id, config_details=config_details)
        print("The response of NotetakerApi->get_notetaker:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling NotetakerApi->get_notetaker: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **grant_id** | **str**| ID of the grant to access. You can also use the email address associated with the grant, or use &#x60;/me/&#x60; to refer to the grant associated with an access token. | 
 **notetaker_id** | **str**| ID of the Notetaker bot to access. | 
 **config_details** | **bool**| When &#x60;true&#x60;, the response includes &#x60;config_resolution&#x60;, which shows the configuration that each of the Notetaker&#39;s settings comes from. The value must be &#x60;true&#x60; or &#x60;false&#x60;. Any other value returns &#x60;400 Bad Request&#x60;. | [optional] 

### Return type

[**InlineObject63**](InlineObject63.md)

### Authorization

[NYLAS_API_KEY](../README.md#NYLAS_API_KEY)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | Success. Returns Notetaker bot. |  -  |
**400** | Bad Request |  -  |
**401** | Unauthorized |  -  |
**403** | Forbidden. The API key doesn&#39;t have the permission that this endpoint requires. |  -  |
**404** | Not Found |  -  |
**429** | Rate limited. The provider or Nylas throttled the request. If a provider throttles a request and says how long to wait, the &#x60;Retry-After&#x60; header gives that number of seconds. When the header is missing, retry with exponential backoff. See [429 rate limit errors by provider](/docs/api/errors/400-response/#429-rate-limit-errors-by-provider). |  * Retry-After - The number of seconds to wait before retrying, rounded up. Present only when the provider, or Nylas for an Agent Account send, said how long to wait. <br>  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **get_notetaker_history**
> InlineObject65 get_notetaker_history(grant_id, notetaker_id)

**Synchronous variant:** `get_notetaker_history_sync(...)` — same parameters and return type, but blocks until completion instead of requiring `await`.

Return Notetaker history

Returns the full history of events and state changes for the specified Notetaker bot.

### Example

* Bearer (NYLAS_API_KEY) Authentication (NYLAS_API_KEY):

```python
import nylas_python_sdk
from nylas_python_sdk.models.inline_object65 import InlineObject65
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
    api_instance = nylas_python_sdk.NotetakerApi(api_client)
    grant_id = 'nyla@example.com' # str | ID of the grant to access. You can also use the email address associated with the grant, or use `/me/` to refer to the grant associated with an access token.
    notetaker_id = '71c807752c744ad0902f64d43e6cc399' # str | ID of the Notetaker bot to access.

    try:
        # Return Notetaker history
        api_response = await api_instance.get_notetaker_history(grant_id, notetaker_id)
        print("The response of NotetakerApi->get_notetaker_history:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling NotetakerApi->get_notetaker_history: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **grant_id** | **str**| ID of the grant to access. You can also use the email address associated with the grant, or use &#x60;/me/&#x60; to refer to the grant associated with an access token. | 
 **notetaker_id** | **str**| ID of the Notetaker bot to access. | 

### Return type

[**InlineObject65**](InlineObject65.md)

### Authorization

[NYLAS_API_KEY](../README.md#NYLAS_API_KEY)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | Success. Returns Notetaker bot history events. |  -  |
**401** | Unauthorized |  -  |
**403** | Forbidden. The API key doesn&#39;t have the permission that this endpoint requires. |  -  |
**404** | Not Found |  -  |
**429** | Rate limited. The provider or Nylas throttled the request. If a provider throttles a request and says how long to wait, the &#x60;Retry-After&#x60; header gives that number of seconds. When the header is missing, retry with exponential backoff. See [429 rate limit errors by provider](/docs/api/errors/400-response/#429-rate-limit-errors-by-provider). |  * Retry-After - The number of seconds to wait before retrying, rounded up. Present only when the provider, or Nylas for an Agent Account send, said how long to wait. <br>  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **get_notetaker_media**
> InlineObject67 get_notetaker_media(grant_id, notetaker_id)

**Synchronous variant:** `get_notetaker_media_sync(...)` — same parameters and return type, but blocks until completion instead of requiring `await`.

Return Notetaker media links

Returns a list of links to media generated by the specified Notetaker bot.

### Example

* Bearer (NYLAS_API_KEY) Authentication (NYLAS_API_KEY):

```python
import nylas_python_sdk
from nylas_python_sdk.models.inline_object67 import InlineObject67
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
    api_instance = nylas_python_sdk.NotetakerApi(api_client)
    grant_id = 'nyla@example.com' # str | ID of the grant to access. You can also use the email address associated with the grant, or use `/me/` to refer to the grant associated with an access token.
    notetaker_id = 'notetaker_id_example' # str | ID of the Notetaker bot to access.

    try:
        # Return Notetaker media links
        api_response = await api_instance.get_notetaker_media(grant_id, notetaker_id)
        print("The response of NotetakerApi->get_notetaker_media:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling NotetakerApi->get_notetaker_media: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **grant_id** | **str**| ID of the grant to access. You can also use the email address associated with the grant, or use &#x60;/me/&#x60; to refer to the grant associated with an access token. | 
 **notetaker_id** | **str**| ID of the Notetaker bot to access. | 

### Return type

[**InlineObject67**](InlineObject67.md)

### Authorization

[NYLAS_API_KEY](../README.md#NYLAS_API_KEY)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json, text/plain

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | Success. Returns Notetaker media. |  -  |
**207** | Multi-Status. Returns the available Notetaker media in the same format as a &#x60;200&#x60; response, and lists the enabled files that Nylas couldn&#39;t generate in &#x60;data.errors&#x60;. |  -  |
**401** | Unauthorized |  -  |
**403** | Forbidden. The API key doesn&#39;t have the permission that this endpoint requires. |  -  |
**404** | Not Found. When the Notetaker doesn&#39;t exist, the response body is a JSON error object. When the Notetaker exists but has no media to return, the response body is a plain-text string: &#x60;media is not yet available&#x60; when the Notetaker hasn&#39;t reached the &#x60;media_available&#x60; state, or &#x60;no media was recorded&#x60; when its state is &#x60;no_media&#x60;. |  -  |
**410** | Gone. The response body is a plain-text string. &#x60;media deleted&#x60; means the media was deleted after exceeding the Notetaker&#39;s retention period. Re-downloading is not possible. See [Notetaker retention policies](/docs/v3/notetaker/retention-policies/) for details on configuring &#x60;retention_time&#x60;. &#x60;media unavailable&#x60; means the Notetaker failed to enter the meeting (its state is &#x60;failed_entry&#x60;), so it has no media. |  -  |
**429** | Rate limited. The provider or Nylas throttled the request. If a provider throttles a request and says how long to wait, the &#x60;Retry-After&#x60; header gives that number of seconds. When the header is missing, retry with exponential backoff. See [429 rate limit errors by provider](/docs/api/errors/400-response/#429-rate-limit-errors-by-provider). |  * Retry-After - The number of seconds to wait before retrying, rounded up. Present only when the provider, or Nylas for an Agent Account send, said how long to wait. <br>  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **invite_notetaker**
> InlineObject63 invite_notetaker(grant_id, notetakers=notetakers)

**Synchronous variant:** `invite_notetaker_sync(...)` — same parameters and return type, but blocks until completion instead of requiring `await`.

Invite Notetaker to meeting

Adds a Notetaker bot to the specified meeting.

You can optionally provide a `config_id` to reference an existing [configuration](/docs/v3/notetaker/configurations/),
or pass `notetaker_settings` inline to create a per-notetaker configuration. If neither is provided,
settings are resolved from the nearest ancestor configuration in the hierarchy. If no
configuration matches the `config_id`, the request returns `404 Not Found` ("configuration not found").

If [dispatch suppression](/docs/v3/notetaker/dispatch-suppression/) is active for the
application, workspace, or grant, requests that would join immediately return
`400 Bad Request` ("notetaker dispatch is disabled") and no Notetaker is created.

To upload a [custom video output image](/docs/v3/notetaker/custom-video-output/),
send the request as `multipart/form-data` with the JSON body in a part named
`notetaker` and the image in a file part referenced by
`notetaker_settings.video_output.file_key`. Small images (up to 1,376,256 decoded
bytes) can be sent inline on `application/json` requests using
`video_output.media_type` and `video_output.data` instead.

### Example

* Bearer (NYLAS_API_KEY) Authentication (NYLAS_API_KEY):

```python
import nylas_python_sdk
from nylas_python_sdk.models.inline_object63 import InlineObject63
from nylas_python_sdk.models.notetakers import Notetakers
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
    api_instance = nylas_python_sdk.NotetakerApi(api_client)
    grant_id = 'nyla@example.com' # str | ID of the grant to access. You can also use the email address associated with the grant, or use `/me/` to refer to the grant associated with an access token.
    notetakers = nylas_python_sdk.Notetakers() # Notetakers |  (optional)

    try:
        # Invite Notetaker to meeting
        api_response = await api_instance.invite_notetaker(grant_id, notetakers=notetakers)
        print("The response of NotetakerApi->invite_notetaker:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling NotetakerApi->invite_notetaker: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **grant_id** | **str**| ID of the grant to access. You can also use the email address associated with the grant, or use &#x60;/me/&#x60; to refer to the grant associated with an access token. | 
 **notetakers** | [**Notetakers**](Notetakers.md)|  | [optional] 

### Return type

[**InlineObject63**](InlineObject63.md)

### Authorization

[NYLAS_API_KEY](../README.md#NYLAS_API_KEY)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**201** | Success. Returns information about Notetaker bot. |  -  |
**400** | Bad Request |  -  |
**401** | Unauthorized |  -  |
**403** | Forbidden. The API key doesn&#39;t have the permission that this endpoint requires. |  -  |
**404** | Not Found |  -  |
**429** | Rate limited. The provider or Nylas throttled the request. If a provider throttles a request and says how long to wait, the &#x60;Retry-After&#x60; header gives that number of seconds. When the header is missing, retry with exponential backoff. See [429 rate limit errors by provider](/docs/api/errors/400-response/#429-rate-limit-errors-by-provider). |  * Retry-After - The number of seconds to wait before retrying, rounded up. Present only when the provider, or Nylas for an Agent Account send, said how long to wait. <br>  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **post_notetaker_leave**
> InlineObject66 post_notetaker_leave(grant_id, notetaker_id)

**Synchronous variant:** `post_notetaker_leave_sync(...)` — same parameters and return type, but blocks until completion instead of requiring `await`.

Remove Notetaker from meeting

Sends a request to the specified Notetaker bot to leave the meeting it's currently attending. If the Notetaker's status is `scheduled`, `connecting`, or `waiting_for_entry`, use the cancel endpoint instead. If the Notetaker has already left the meeting, the request returns `200 OK`.

### Example

* Bearer (NYLAS_API_KEY) Authentication (NYLAS_API_KEY):

```python
import nylas_python_sdk
from nylas_python_sdk.models.inline_object66 import InlineObject66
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
    api_instance = nylas_python_sdk.NotetakerApi(api_client)
    grant_id = 'grant_id_example' # str | ID of the grant to access.
    notetaker_id = 'notetaker_id_example' # str | ID of the Notetaker bot to access.

    try:
        # Remove Notetaker from meeting
        api_response = await api_instance.post_notetaker_leave(grant_id, notetaker_id)
        print("The response of NotetakerApi->post_notetaker_leave:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling NotetakerApi->post_notetaker_leave: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **grant_id** | **str**| ID of the grant to access. | 
 **notetaker_id** | **str**| ID of the Notetaker bot to access. | 

### Return type

[**InlineObject66**](InlineObject66.md)

### Authorization

[NYLAS_API_KEY](../README.md#NYLAS_API_KEY)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | OK. Also returned when the Notetaker has already left the meeting. |  -  |
**401** | Unauthorized |  -  |
**403** | Forbidden. The API key doesn&#39;t have the permission that this endpoint requires. |  -  |
**404** | Not Found |  -  |
**409** | Conflict |  -  |
**429** | Rate limited. The provider or Nylas throttled the request. If a provider throttles a request and says how long to wait, the &#x60;Retry-After&#x60; header gives that number of seconds. When the header is missing, retry with exponential backoff. See [429 rate limit errors by provider](/docs/api/errors/400-response/#429-rate-limit-errors-by-provider). |  * Retry-After - The number of seconds to wait before retrying, rounded up. Present only when the provider, or Nylas for an Agent Account send, said how long to wait. <br>  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **update_notetaker**
> InlineObject63 update_notetaker(grant_id, notetaker_id, update_notetaker_request=update_notetaker_request)

**Synchronous variant:** `update_notetaker_sync(...)` — same parameters and return type, but blocks until completion instead of requiring `await`.

Update scheduled Notetaker

Updates the specified scheduled Notetaker bot.
Only Notetakers in the `scheduled` state can be updated. After the bot joins
the meeting, this endpoint returns `400 Bad Request` with the message
`notetaker is not in scheduled state`.

To upload a [custom video output image](/docs/v3/notetaker/custom-video-output/),
send the request as `multipart/form-data` with the JSON body in a part named
`notetaker` and the image in a file part referenced by
`notetaker_settings.video_output.file_key`. Small images (up to 1,376,256 decoded
bytes) can be sent inline on `application/json` requests using
`video_output.media_type` and `video_output.data` instead.

### Example

* Bearer (NYLAS_API_KEY) Authentication (NYLAS_API_KEY):

```python
import nylas_python_sdk
from nylas_python_sdk.models.inline_object63 import InlineObject63
from nylas_python_sdk.models.update_notetaker_request import UpdateNotetakerRequest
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
    api_instance = nylas_python_sdk.NotetakerApi(api_client)
    grant_id = 'nyla@example.com' # str | ID of the grant to access. You can also use the email address associated with the grant, or use `/me/` to refer to the grant associated with an access token.
    notetaker_id = '71c807752c744ad0902f64d43e6cc399' # str | ID of the Notetaker bot to access.
    update_notetaker_request = nylas_python_sdk.UpdateNotetakerRequest() # UpdateNotetakerRequest |  (optional)

    try:
        # Update scheduled Notetaker
        api_response = await api_instance.update_notetaker(grant_id, notetaker_id, update_notetaker_request=update_notetaker_request)
        print("The response of NotetakerApi->update_notetaker:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling NotetakerApi->update_notetaker: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **grant_id** | **str**| ID of the grant to access. You can also use the email address associated with the grant, or use &#x60;/me/&#x60; to refer to the grant associated with an access token. | 
 **notetaker_id** | **str**| ID of the Notetaker bot to access. | 
 **update_notetaker_request** | [**UpdateNotetakerRequest**](UpdateNotetakerRequest.md)|  | [optional] 

### Return type

[**InlineObject63**](InlineObject63.md)

### Authorization

[NYLAS_API_KEY](../README.md#NYLAS_API_KEY)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | Success. Returns Notetaker bot. |  -  |
**400** | Bad Request |  -  |
**401** | Unauthorized |  -  |
**403** | Forbidden. The API key doesn&#39;t have the permission that this endpoint requires. |  -  |
**404** | Not Found |  -  |
**429** | Rate limited. The provider or Nylas throttled the request. If a provider throttles a request and says how long to wait, the &#x60;Retry-After&#x60; header gives that number of seconds. When the header is missing, retry with exponential backoff. See [429 rate limit errors by provider](/docs/api/errors/400-response/#429-rate-limit-errors-by-provider). |  * Retry-After - The number of seconds to wait before retrying, rounded up. Present only when the provider, or Nylas for an Agent Account send, said how long to wait. <br>  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

