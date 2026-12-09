# nylas_python_sdk.StandaloneNotetakerApi

All URIs are relative to *https://api.us.nylas.com*

Method | HTTP request | Description
------------- | ------------- | -------------
[**cancel_standalone_notetaker**](StandaloneNotetakerApi.md#cancel_standalone_notetaker) | **DELETE** /v3/notetakers/{notetaker_id}/cancel | Cancel standalone Notetaker before it joins
[**delete_standalone_notetaker**](StandaloneNotetakerApi.md#delete_standalone_notetaker) | **DELETE** /v3/notetakers/{notetaker_id} | Delete a standalone Notetaker
[**get_all_standalone_notetakers**](StandaloneNotetakerApi.md#get_all_standalone_notetakers) | **GET** /v3/notetakers | Return all standalone Notetakers
[**get_standalone_notetaker**](StandaloneNotetakerApi.md#get_standalone_notetaker) | **GET** /v3/notetakers/{notetaker_id} | Return a standalone Notetaker
[**get_standalone_notetaker_history**](StandaloneNotetakerApi.md#get_standalone_notetaker_history) | **GET** /v3/notetakers/{notetaker_id}/history | Return standalone Notetaker history
[**get_standalone_notetaker_media**](StandaloneNotetakerApi.md#get_standalone_notetaker_media) | **GET** /v3/notetakers/{notetaker_id}/media | Return standalone Notetaker media links
[**invite_standalone_notetaker**](StandaloneNotetakerApi.md#invite_standalone_notetaker) | **POST** /v3/notetakers | Invite standalone Notetaker to meeting
[**post_standalone_notetaker_leave**](StandaloneNotetakerApi.md#post_standalone_notetaker_leave) | **POST** /v3/notetakers/{notetaker_id}/leave | Remove standalone Notetaker from meeting
[**update_standalone_notetaker**](StandaloneNotetakerApi.md#update_standalone_notetaker) | **PATCH** /v3/notetakers/{notetaker_id} | Update standalone Notetaker


# **cancel_standalone_notetaker**
> InlineObject64 cancel_standalone_notetaker(notetaker_id)

**Synchronous variant:** `cancel_standalone_notetaker_sync(...)` — same parameters and return type, but blocks until completion instead of requiring `await`.

Cancel standalone Notetaker before it joins

Cancels a standalone Notetaker while its status is `scheduled`, `connecting`, or `waiting_for_entry`, preventing it from joining the meeting. After you cancel a Notetaker, Nylas removes it, and requests for that Notetaker return a `404` error. After the Notetaker joins the meeting, use the leave endpoint. To permanently delete a Notetaker in any state, use the delete endpoint instead.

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
    api_instance = nylas_python_sdk.StandaloneNotetakerApi(api_client)
    notetaker_id = 'notetaker_id_example' # str | ID of the Notetaker bot to access.

    try:
        # Cancel standalone Notetaker before it joins
        api_response = await api_instance.cancel_standalone_notetaker(notetaker_id)
        print("The response of StandaloneNotetakerApi->cancel_standalone_notetaker:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling StandaloneNotetakerApi->cancel_standalone_notetaker: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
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

# **delete_standalone_notetaker**
> InlineObject64 delete_standalone_notetaker(notetaker_id)

**Synchronous variant:** `delete_standalone_notetaker_sync(...)` — same parameters and return type, but blocks until completion instead of requiring `await`.

Delete a standalone Notetaker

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
    api_instance = nylas_python_sdk.StandaloneNotetakerApi(api_client)
    notetaker_id = '71c807752c744ad0902f64d43e6cc399' # str | ID of the Notetaker bot to access.

    try:
        # Delete a standalone Notetaker
        api_response = await api_instance.delete_standalone_notetaker(notetaker_id)
        print("The response of StandaloneNotetakerApi->delete_standalone_notetaker:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling StandaloneNotetakerApi->delete_standalone_notetaker: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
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

# **get_all_standalone_notetakers**
> InlineObject69 get_all_standalone_notetakers(join_time_end=join_time_end, join_time_start=join_time_start, limit=limit, order_by=order_by, order_direction=order_direction, state=state, page_token=page_token, prev_page_token=prev_page_token)

**Synchronous variant:** `get_all_standalone_notetakers_sync(...)` — same parameters and return type, but blocks until completion instead of requiring `await`.

Return all standalone Notetakers

Returns a list of standalone Notetaker bots.

### Example

* Bearer (NYLAS_API_KEY) Authentication (NYLAS_API_KEY):

```python
import nylas_python_sdk
from nylas_python_sdk.models.inline_object69 import InlineObject69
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
    api_instance = nylas_python_sdk.StandaloneNotetakerApi(api_client)
    join_time_end = 56 # int | Filter for Notetaker bots that have join times that end at or are before a specific time, in Unix timestamp format. (optional)
    join_time_start = 56 # int | Filter for Notetaker bots that have join times that start at or after a specific time, in Unix timestamp format. (optional)
    limit = 50 # int | The maximum number of objects to return. See [Pagination](/docs/reference/api/#pagination) for more information. (optional) (default to 50)
    order_by = 'created_at' # str | The field to order the Notetaker bots by. (optional) (default to 'created_at')
    order_direction = 'asc' # str | The direction to order the Notetaker bots by. (optional) (default to 'asc')
    state = 'state_example' # str | Filter for Notetaker bots with the specified meeting state. To filter for more than one state, repeat the parameter. (optional)
    page_token = 'page_token_example' # str | An identifier that specifies which page of data to return. You can get this value from the `next_cursor` response field. See [Pagination](/docs/reference/api/#pagination) for more information. (optional)
    prev_page_token = 'prev_page_token_example' # str | An identifier that specifies which page of data to return. You can get this value from the `prev_cursor` response field. See [Pagination](/docs/reference/api/#pagination) for more information. (optional)

    try:
        # Return all standalone Notetakers
        api_response = await api_instance.get_all_standalone_notetakers(join_time_end=join_time_end, join_time_start=join_time_start, limit=limit, order_by=order_by, order_direction=order_direction, state=state, page_token=page_token, prev_page_token=prev_page_token)
        print("The response of StandaloneNotetakerApi->get_all_standalone_notetakers:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling StandaloneNotetakerApi->get_all_standalone_notetakers: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **join_time_end** | **int**| Filter for Notetaker bots that have join times that end at or are before a specific time, in Unix timestamp format. | [optional] 
 **join_time_start** | **int**| Filter for Notetaker bots that have join times that start at or after a specific time, in Unix timestamp format. | [optional] 
 **limit** | **int**| The maximum number of objects to return. See [Pagination](/docs/reference/api/#pagination) for more information. | [optional] [default to 50]
 **order_by** | **str**| The field to order the Notetaker bots by. | [optional] [default to &#39;created_at&#39;]
 **order_direction** | **str**| The direction to order the Notetaker bots by. | [optional] [default to &#39;asc&#39;]
 **state** | **str**| Filter for Notetaker bots with the specified meeting state. To filter for more than one state, repeat the parameter. | [optional] 
 **page_token** | **str**| An identifier that specifies which page of data to return. You can get this value from the &#x60;next_cursor&#x60; response field. See [Pagination](/docs/reference/api/#pagination) for more information. | [optional] 
 **prev_page_token** | **str**| An identifier that specifies which page of data to return. You can get this value from the &#x60;prev_cursor&#x60; response field. See [Pagination](/docs/reference/api/#pagination) for more information. | [optional] 

### Return type

[**InlineObject69**](InlineObject69.md)

### Authorization

[NYLAS_API_KEY](../README.md#NYLAS_API_KEY)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | Success. Returns list of standalone Notetaker bots. |  -  |
**400** | Bad Request |  -  |
**401** | Unauthorized |  -  |
**403** | Forbidden. The API key doesn&#39;t have the permission that this endpoint requires. |  -  |
**429** | Rate limited. The provider or Nylas throttled the request. If a provider throttles a request and says how long to wait, the &#x60;Retry-After&#x60; header gives that number of seconds. When the header is missing, retry with exponential backoff. See [429 rate limit errors by provider](/docs/api/errors/400-response/#429-rate-limit-errors-by-provider). |  * Retry-After - The number of seconds to wait before retrying, rounded up. Present only when the provider, or Nylas for an Agent Account send, said how long to wait. <br>  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **get_standalone_notetaker**
> InlineObject70 get_standalone_notetaker(notetaker_id, config_details=config_details)

**Synchronous variant:** `get_standalone_notetaker_sync(...)` — same parameters and return type, but blocks until completion instead of requiring `await`.

Return a standalone Notetaker

Returns the specified Notetaker bot and its details.

### Example

* Bearer (NYLAS_API_KEY) Authentication (NYLAS_API_KEY):

```python
import nylas_python_sdk
from nylas_python_sdk.models.inline_object70 import InlineObject70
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
    api_instance = nylas_python_sdk.StandaloneNotetakerApi(api_client)
    notetaker_id = '71c807752c744ad0902f64d43e6cc399' # str | ID of the Notetaker bot to access.
    config_details = True # bool | When `true`, the response includes `config_resolution`, which shows the configuration that each of the Notetaker's settings comes from. The value must be `true` or `false`. Any other value returns `400 Bad Request`. (optional)

    try:
        # Return a standalone Notetaker
        api_response = await api_instance.get_standalone_notetaker(notetaker_id, config_details=config_details)
        print("The response of StandaloneNotetakerApi->get_standalone_notetaker:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling StandaloneNotetakerApi->get_standalone_notetaker: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **notetaker_id** | **str**| ID of the Notetaker bot to access. | 
 **config_details** | **bool**| When &#x60;true&#x60;, the response includes &#x60;config_resolution&#x60;, which shows the configuration that each of the Notetaker&#39;s settings comes from. The value must be &#x60;true&#x60; or &#x60;false&#x60;. Any other value returns &#x60;400 Bad Request&#x60;. | [optional] 

### Return type

[**InlineObject70**](InlineObject70.md)

### Authorization

[NYLAS_API_KEY](../README.md#NYLAS_API_KEY)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | Success. Returns standalone Notetaker bot. |  -  |
**400** | Bad Request |  -  |
**401** | Unauthorized |  -  |
**403** | Forbidden. The API key doesn&#39;t have the permission that this endpoint requires. |  -  |
**404** | Not Found |  -  |
**429** | Rate limited. The provider or Nylas throttled the request. If a provider throttles a request and says how long to wait, the &#x60;Retry-After&#x60; header gives that number of seconds. When the header is missing, retry with exponential backoff. See [429 rate limit errors by provider](/docs/api/errors/400-response/#429-rate-limit-errors-by-provider). |  * Retry-After - The number of seconds to wait before retrying, rounded up. Present only when the provider, or Nylas for an Agent Account send, said how long to wait. <br>  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **get_standalone_notetaker_history**
> InlineObject71 get_standalone_notetaker_history(notetaker_id)

**Synchronous variant:** `get_standalone_notetaker_history_sync(...)` — same parameters and return type, but blocks until completion instead of requiring `await`.

Return standalone Notetaker history

Returns the full history of events and state changes for the specified standalone Notetaker bot.

### Example

* Bearer (NYLAS_API_KEY) Authentication (NYLAS_API_KEY):

```python
import nylas_python_sdk
from nylas_python_sdk.models.inline_object71 import InlineObject71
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
    api_instance = nylas_python_sdk.StandaloneNotetakerApi(api_client)
    notetaker_id = '71c807752c744ad0902f64d43e6cc399' # str | ID of the standalone Notetaker bot to access.

    try:
        # Return standalone Notetaker history
        api_response = await api_instance.get_standalone_notetaker_history(notetaker_id)
        print("The response of StandaloneNotetakerApi->get_standalone_notetaker_history:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling StandaloneNotetakerApi->get_standalone_notetaker_history: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **notetaker_id** | **str**| ID of the standalone Notetaker bot to access. | 

### Return type

[**InlineObject71**](InlineObject71.md)

### Authorization

[NYLAS_API_KEY](../README.md#NYLAS_API_KEY)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | Success. Returns standalone Notetaker bot history events. |  -  |
**401** | Unauthorized |  -  |
**403** | Forbidden. The API key doesn&#39;t have the permission that this endpoint requires. |  -  |
**404** | Not Found |  -  |
**429** | Rate limited. The provider or Nylas throttled the request. If a provider throttles a request and says how long to wait, the &#x60;Retry-After&#x60; header gives that number of seconds. When the header is missing, retry with exponential backoff. See [429 rate limit errors by provider](/docs/api/errors/400-response/#429-rate-limit-errors-by-provider). |  * Retry-After - The number of seconds to wait before retrying, rounded up. Present only when the provider, or Nylas for an Agent Account send, said how long to wait. <br>  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **get_standalone_notetaker_media**
> InlineObject67 get_standalone_notetaker_media(notetaker_id)

**Synchronous variant:** `get_standalone_notetaker_media_sync(...)` — same parameters and return type, but blocks until completion instead of requiring `await`.

Return standalone Notetaker media links

Returns a list of links to media generated by the specified standalone Notetaker bot.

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
    api_instance = nylas_python_sdk.StandaloneNotetakerApi(api_client)
    notetaker_id = 'notetaker_id_example' # str | ID of the Notetaker bot to access.

    try:
        # Return standalone Notetaker media links
        api_response = await api_instance.get_standalone_notetaker_media(notetaker_id)
        print("The response of StandaloneNotetakerApi->get_standalone_notetaker_media:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling StandaloneNotetakerApi->get_standalone_notetaker_media: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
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

# **invite_standalone_notetaker**
> InlineObject70 invite_standalone_notetaker(notetakers=notetakers)

**Synchronous variant:** `invite_standalone_notetaker_sync(...)` — same parameters and return type, but blocks until completion instead of requiring `await`.

Invite standalone Notetaker to meeting

Adds a standalone Notetaker bot to the specified meeting.

You can optionally provide a `config_id` to reference an existing [configuration](/docs/v3/notetaker/configurations/),
or pass `notetaker_settings` inline to create a per-notetaker configuration. If neither is provided,
settings are resolved from the nearest ancestor configuration in the hierarchy. If no
configuration matches the `config_id`, the request returns `404 Not Found` ("configuration not found").

If [dispatch suppression](/docs/v3/notetaker/dispatch-suppression/) is active for the
application or workspace, requests that would join immediately return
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
from nylas_python_sdk.models.inline_object70 import InlineObject70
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
    api_instance = nylas_python_sdk.StandaloneNotetakerApi(api_client)
    notetakers = nylas_python_sdk.Notetakers() # Notetakers |  (optional)

    try:
        # Invite standalone Notetaker to meeting
        api_response = await api_instance.invite_standalone_notetaker(notetakers=notetakers)
        print("The response of StandaloneNotetakerApi->invite_standalone_notetaker:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling StandaloneNotetakerApi->invite_standalone_notetaker: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **notetakers** | [**Notetakers**](Notetakers.md)|  | [optional] 

### Return type

[**InlineObject70**](InlineObject70.md)

### Authorization

[NYLAS_API_KEY](../README.md#NYLAS_API_KEY)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**201** | Success. Returns information about standalone Notetaker bot. |  -  |
**400** | Bad Request |  -  |
**401** | Unauthorized |  -  |
**403** | Forbidden. The API key doesn&#39;t have the permission that this endpoint requires. |  -  |
**404** | Not Found |  -  |
**429** | Rate limited. The provider or Nylas throttled the request. If a provider throttles a request and says how long to wait, the &#x60;Retry-After&#x60; header gives that number of seconds. When the header is missing, retry with exponential backoff. See [429 rate limit errors by provider](/docs/api/errors/400-response/#429-rate-limit-errors-by-provider). |  * Retry-After - The number of seconds to wait before retrying, rounded up. Present only when the provider, or Nylas for an Agent Account send, said how long to wait. <br>  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **post_standalone_notetaker_leave**
> InlineObject66 post_standalone_notetaker_leave(notetaker_id)

**Synchronous variant:** `post_standalone_notetaker_leave_sync(...)` — same parameters and return type, but blocks until completion instead of requiring `await`.

Remove standalone Notetaker from meeting

Sends a request to the specified standalone Notetaker bot to leave the meeting it's currently attending. If the Notetaker's status is `scheduled`, `connecting`, or `waiting_for_entry`, use the cancel endpoint instead. If the Notetaker has already left the meeting, the request returns `200 OK`.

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
    api_instance = nylas_python_sdk.StandaloneNotetakerApi(api_client)
    notetaker_id = 'notetaker_id_example' # str | ID of the Notetaker bot to access.

    try:
        # Remove standalone Notetaker from meeting
        api_response = await api_instance.post_standalone_notetaker_leave(notetaker_id)
        print("The response of StandaloneNotetakerApi->post_standalone_notetaker_leave:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling StandaloneNotetakerApi->post_standalone_notetaker_leave: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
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

# **update_standalone_notetaker**
> InlineObject70 update_standalone_notetaker(notetaker_id, update_notetaker_request=update_notetaker_request)

**Synchronous variant:** `update_standalone_notetaker_sync(...)` — same parameters and return type, but blocks until completion instead of requiring `await`.

Update standalone Notetaker

Updates the specified scheduled standalone Notetaker bot.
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
from nylas_python_sdk.models.inline_object70 import InlineObject70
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
    api_instance = nylas_python_sdk.StandaloneNotetakerApi(api_client)
    notetaker_id = '71c807752c744ad0902f64d43e6cc399' # str | ID of the Notetaker bot to access.
    update_notetaker_request = nylas_python_sdk.UpdateNotetakerRequest() # UpdateNotetakerRequest |  (optional)

    try:
        # Update standalone Notetaker
        api_response = await api_instance.update_standalone_notetaker(notetaker_id, update_notetaker_request=update_notetaker_request)
        print("The response of StandaloneNotetakerApi->update_standalone_notetaker:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling StandaloneNotetakerApi->update_standalone_notetaker: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **notetaker_id** | **str**| ID of the Notetaker bot to access. | 
 **update_notetaker_request** | [**UpdateNotetakerRequest**](UpdateNotetakerRequest.md)|  | [optional] 

### Return type

[**InlineObject70**](InlineObject70.md)

### Authorization

[NYLAS_API_KEY](../README.md#NYLAS_API_KEY)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | Success. Returns standalone Notetaker bot. |  -  |
**400** | Bad Request |  -  |
**401** | Unauthorized |  -  |
**403** | Forbidden. The API key doesn&#39;t have the permission that this endpoint requires. |  -  |
**404** | Not Found |  -  |
**429** | Rate limited. The provider or Nylas throttled the request. If a provider throttles a request and says how long to wait, the &#x60;Retry-After&#x60; header gives that number of seconds. When the header is missing, retry with exponential backoff. See [429 rate limit errors by provider](/docs/api/errors/400-response/#429-rate-limit-errors-by-provider). |  * Retry-After - The number of seconds to wait before retrying, rounded up. Present only when the provider, or Nylas for an Agent Account send, said how long to wait. <br>  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

