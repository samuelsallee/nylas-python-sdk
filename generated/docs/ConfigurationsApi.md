# nylas_python_sdk.ConfigurationsApi

All URIs are relative to *https://api.us.nylas.com*

Method | HTTP request | Description
------------- | ------------- | -------------
[**delete_configurations_id**](ConfigurationsApi.md#delete_configurations_id) | **DELETE** /v3/grants/{grant_id}/scheduling/configurations/{configuration_id} | Delete a Configuration
[**get_configurations**](ConfigurationsApi.md#get_configurations) | **GET** /v3/grants/{grant_id}/scheduling/configurations | Return all Configuration objects
[**get_configurations_id**](ConfigurationsApi.md#get_configurations_id) | **GET** /v3/grants/{grant_id}/scheduling/configurations/{configuration_id} | Return a Configuration
[**post_configurations**](ConfigurationsApi.md#post_configurations) | **POST** /v3/grants/{grant_id}/scheduling/configurations | Create Configuration
[**put_configurations_id**](ConfigurationsApi.md#put_configurations_id) | **PUT** /v3/grants/{grant_id}/scheduling/configurations/{configuration_id} | Update Configuration


# **delete_configurations_id**
> DeleteBookingsId200Response delete_configurations_id(grant_id, configuration_id)

**Synchronous variant:** `delete_configurations_id_sync(...)` — same parameters and return type, but blocks until completion instead of requiring `await`.

Delete a Configuration

Deletes the specified Configuration object.

### Example

* Bearer (NYLAS_API_KEY) Authentication (NYLAS_API_KEY):

```python
import nylas_python_sdk
from nylas_python_sdk.models.delete_bookings_id200_response import DeleteBookingsId200Response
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
    api_instance = nylas_python_sdk.ConfigurationsApi(api_client)
    grant_id = 'nyla@example.com' # str | ID of the grant to access. You can also use the email address associated with the grant, or use `/me/` to refer to the grant associated with an access token.
    configuration_id = 'configuration_id_example' # str | The ID of the Configuration object to access.

    try:
        # Delete a Configuration
        api_response = await api_instance.delete_configurations_id(grant_id, configuration_id)
        print("The response of ConfigurationsApi->delete_configurations_id:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling ConfigurationsApi->delete_configurations_id: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **grant_id** | **str**| ID of the grant to access. You can also use the email address associated with the grant, or use &#x60;/me/&#x60; to refer to the grant associated with an access token. | 
 **configuration_id** | **str**| The ID of the Configuration object to access. | 

### Return type

[**DeleteBookingsId200Response**](DeleteBookingsId200Response.md)

### Authorization

[NYLAS_API_KEY](../README.md#NYLAS_API_KEY)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | Delete Succeeded |  -  |
**400** | Bad Request |  -  |
**401** | Unauthorized |  -  |
**403** | Forbidden |  -  |
**404** | Not Found |  -  |
**429** | Rate limited. The provider or Nylas throttled the request. If a provider throttles a request and says how long to wait, the &#x60;Retry-After&#x60; header gives that number of seconds. When the header is missing, retry with exponential backoff. See [429 rate limit errors by provider](/docs/api/errors/400-response/#429-rate-limit-errors-by-provider). |  * Retry-After - The number of seconds to wait before retrying, rounded up. Present only when the provider, or Nylas for an Agent Account send, said how long to wait. <br>  |
**504** | Provider Failure |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **get_configurations**
> InlineObject87 get_configurations(grant_id, limit=limit, page_token=page_token, order_direction=order_direction, created_at_from=created_at_from, created_at_to=created_at_to)

**Synchronous variant:** `get_configurations_sync(...)` — same parameters and return type, but blocks until completion instead of requiring `await`.

Return all Configuration objects

Returns all Configuration objects.

### Example

* Bearer (NYLAS_API_KEY) Authentication (NYLAS_API_KEY):

```python
import nylas_python_sdk
from nylas_python_sdk.models.inline_object87 import InlineObject87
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
    api_instance = nylas_python_sdk.ConfigurationsApi(api_client)
    grant_id = 'nyla@example.com' # str | ID of the grant to access. You can also use the email address associated with the grant, or use `/me/` to refer to the grant associated with an access token.
    limit = 100 # int | The maximum number of objects to return. Nylas treats values above `200` as `200`. See [Pagination](/docs/reference/api/#pagination) for more information. (optional) (default to 100)
    page_token = 'page_token_example' # str | An identifier that specifies which page of data to return. You can get this value from the `next_cursor` response field. See [Pagination](/docs/reference/api/#pagination) for more information. (optional)
    order_direction = 'DESC' # str | The direction in which to sort the results by creation time. The value isn't case-sensitive. (optional) (default to 'DESC')
    created_at_from = 56 # int | Filter for Configurations created at or after the specified time, in seconds using the Unix timestamp format. (optional)
    created_at_to = 56 # int | Filter for Configurations created at or before the specified time, in seconds using the Unix timestamp format. (optional)

    try:
        # Return all Configuration objects
        api_response = await api_instance.get_configurations(grant_id, limit=limit, page_token=page_token, order_direction=order_direction, created_at_from=created_at_from, created_at_to=created_at_to)
        print("The response of ConfigurationsApi->get_configurations:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling ConfigurationsApi->get_configurations: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **grant_id** | **str**| ID of the grant to access. You can also use the email address associated with the grant, or use &#x60;/me/&#x60; to refer to the grant associated with an access token. | 
 **limit** | **int**| The maximum number of objects to return. Nylas treats values above &#x60;200&#x60; as &#x60;200&#x60;. See [Pagination](/docs/reference/api/#pagination) for more information. | [optional] [default to 100]
 **page_token** | **str**| An identifier that specifies which page of data to return. You can get this value from the &#x60;next_cursor&#x60; response field. See [Pagination](/docs/reference/api/#pagination) for more information. | [optional] 
 **order_direction** | **str**| The direction in which to sort the results by creation time. The value isn&#39;t case-sensitive. | [optional] [default to &#39;DESC&#39;]
 **created_at_from** | **int**| Filter for Configurations created at or after the specified time, in seconds using the Unix timestamp format. | [optional] 
 **created_at_to** | **int**| Filter for Configurations created at or before the specified time, in seconds using the Unix timestamp format. | [optional] 

### Return type

[**InlineObject87**](InlineObject87.md)

### Authorization

[NYLAS_API_KEY](../README.md#NYLAS_API_KEY)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | Configuration objects returned |  -  |
**400** | Bad Request |  -  |
**401** | Unauthorized |  -  |
**403** | Forbidden |  -  |
**429** | Rate limited. The provider or Nylas throttled the request. If a provider throttles a request and says how long to wait, the &#x60;Retry-After&#x60; header gives that number of seconds. When the header is missing, retry with exponential backoff. See [429 rate limit errors by provider](/docs/api/errors/400-response/#429-rate-limit-errors-by-provider). |  * Retry-After - The number of seconds to wait before retrying, rounded up. Present only when the provider, or Nylas for an Agent Account send, said how long to wait. <br>  |
**504** | Provider Failure |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **get_configurations_id**
> InlineObject88 get_configurations_id(grant_id, configuration_id)

**Synchronous variant:** `get_configurations_id_sync(...)` — same parameters and return type, but blocks until completion instead of requiring `await`.

Return a Configuration

Returns the specified Configuration object.

### Example

* Bearer (NYLAS_API_KEY) Authentication (NYLAS_API_KEY):

```python
import nylas_python_sdk
from nylas_python_sdk.models.inline_object88 import InlineObject88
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
    api_instance = nylas_python_sdk.ConfigurationsApi(api_client)
    grant_id = 'nyla@example.com' # str | ID of the grant to access. You can also use the email address associated with the grant, or use `/me/` to refer to the grant associated with an access token.
    configuration_id = 'configuration_id_example' # str | The ID of the Configuration object to access.

    try:
        # Return a Configuration
        api_response = await api_instance.get_configurations_id(grant_id, configuration_id)
        print("The response of ConfigurationsApi->get_configurations_id:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling ConfigurationsApi->get_configurations_id: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **grant_id** | **str**| ID of the grant to access. You can also use the email address associated with the grant, or use &#x60;/me/&#x60; to refer to the grant associated with an access token. | 
 **configuration_id** | **str**| The ID of the Configuration object to access. | 

### Return type

[**InlineObject88**](InlineObject88.md)

### Authorization

[NYLAS_API_KEY](../README.md#NYLAS_API_KEY)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | Configuration returned |  -  |
**400** | Bad Request |  -  |
**401** | Unauthorized |  -  |
**403** | Forbidden |  -  |
**404** | Not Found |  -  |
**429** | Rate limited. The provider or Nylas throttled the request. If a provider throttles a request and says how long to wait, the &#x60;Retry-After&#x60; header gives that number of seconds. When the header is missing, retry with exponential backoff. See [429 rate limit errors by provider](/docs/api/errors/400-response/#429-rate-limit-errors-by-provider). |  * Retry-After - The number of seconds to wait before retrying, rounded up. Present only when the provider, or Nylas for an Agent Account send, said how long to wait. <br>  |
**504** | Provider Failure |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **post_configurations**
> InlineObject88 post_configurations(grant_id, post_configurations_request=post_configurations_request)

**Synchronous variant:** `post_configurations_sync(...)` — same parameters and return type, but blocks until completion instead of requiring `await`.

Create Configuration

Creates a Configuration object that you use to define settings and preferences for a scheduling
session.

### Duplicate email notifications

If the organizer in a scheduling session is a Microsoft account user, both the organizer and all
attendees might receive duplicate email notifications, including booking confirmations, rescheduling
and cancellation notifications, and reminders. This is because of the way Microsoft handles email
notifications. If you set notifications in Scheduler, Microsoft also sends its own notifications
to the event organizer and attendees. Microsoft doesn't provide a way to disable these
notifications.

### Metadata as additional fields

You can add metadata fields (`type: metadata`) to your Configuration to store custom information
about a booking. For example, you can add campaign tags, keywords, or a logo URL. Set the value in
the field's `default`. Configurations don't have a top-level `metadata` object, and a metadata
field isn't the same as the `metadata` object on events and messages. It's a hidden field on the
booking form.

The Scheduler UI doesn't display metadata fields. When a guest books through the hosted scheduling
page or the `nylas-scheduling` component, the page sends each metadata field's `default` with the
booking. The component's `bookingInfo.additionalFields` property overrides the `default`.

The Bookings API doesn't read `default`, `required`, or `pattern`. If your own code creates
bookings with `POST /v3/scheduling/bookings`, include the values in the request's
`additional_fields`. The API checks only that each key exists in the Configuration, and returns
`Additional field '<key>' not found in configuration` if it doesn't. Values are strings.

Booking webhook notifications (`booking.created`, `booking.rescheduled`, `booking.cancelled`,
`booking.pending`, and `booking.reminder`) include your metadata fields in
`booking_info.additional_fields`. For group events, `booking.reminder` sends `additional_fields` as
`null`. Calendar event webhooks (for example, `event.updated`) do _not_ include them. Scheduler's
own email notifications don't display them, but
[workflow templates](/docs/cookbook/workflows/metadata-in-workflows/) can read them.

Guests can read and change metadata field values in the browser, so don't use them for routing,
pricing, or secrets.

To identify Scheduler-related changes in event webhooks instead, use the metadata that Scheduler
stamps on the calendar events it creates. For more information, see the
[`event.updated` notification schema](/docs/reference/notifications/events/event-updated/).

### Example

* Bearer (NYLAS_API_KEY) Authentication (NYLAS_API_KEY):

```python
import nylas_python_sdk
from nylas_python_sdk.models.inline_object88 import InlineObject88
from nylas_python_sdk.models.post_configurations_request import PostConfigurationsRequest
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
    api_instance = nylas_python_sdk.ConfigurationsApi(api_client)
    grant_id = 'nyla@example.com' # str | ID of the grant to access. You can also use the email address associated with the grant, or use `/me/` to refer to the grant associated with an access token.
    post_configurations_request = nylas_python_sdk.PostConfigurationsRequest() # PostConfigurationsRequest |  (optional)

    try:
        # Create Configuration
        api_response = await api_instance.post_configurations(grant_id, post_configurations_request=post_configurations_request)
        print("The response of ConfigurationsApi->post_configurations:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling ConfigurationsApi->post_configurations: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **grant_id** | **str**| ID of the grant to access. You can also use the email address associated with the grant, or use &#x60;/me/&#x60; to refer to the grant associated with an access token. | 
 **post_configurations_request** | [**PostConfigurationsRequest**](PostConfigurationsRequest.md)|  | [optional] 

### Return type

[**InlineObject88**](InlineObject88.md)

### Authorization

[NYLAS_API_KEY](../README.md#NYLAS_API_KEY)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | Configuration returned |  -  |
**400** | Bad Request |  -  |
**401** | Unauthorized |  -  |
**403** | Forbidden |  -  |
**429** | Rate limited. The provider or Nylas throttled the request. If a provider throttles a request and says how long to wait, the &#x60;Retry-After&#x60; header gives that number of seconds. When the header is missing, retry with exponential backoff. See [429 rate limit errors by provider](/docs/api/errors/400-response/#429-rate-limit-errors-by-provider). |  * Retry-After - The number of seconds to wait before retrying, rounded up. Present only when the provider, or Nylas for an Agent Account send, said how long to wait. <br>  |
**504** | Provider Failure |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **put_configurations_id**
> InlineObject88 put_configurations_id(grant_id, configuration_id, put_configurations_id_request=put_configurations_id_request)

**Synchronous variant:** `put_configurations_id_sync(...)` — same parameters and return type, but blocks until completion instead of requiring `await`.

Update Configuration

Updates the specified Configuration object.

A `PUT` request merges your request body into the existing Configuration. Settings you leave out
keep their current values, including settings inside nested objects you include. A few fields are
replaced as a whole instead:

- `scheduler.additional_fields`: include every field you want to keep, not only the one you're
  adding or changing.
- `scheduler.notetaker_settings`
- Arrays, except `participants`, whose entries are merged by `email`.

### Example

* Bearer (NYLAS_API_KEY) Authentication (NYLAS_API_KEY):

```python
import nylas_python_sdk
from nylas_python_sdk.models.inline_object88 import InlineObject88
from nylas_python_sdk.models.put_configurations_id_request import PutConfigurationsIdRequest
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
    api_instance = nylas_python_sdk.ConfigurationsApi(api_client)
    grant_id = 'nyla@example.com' # str | ID of the grant to access. You can also use the email address associated with the grant, or use `/me/` to refer to the grant associated with an access token.
    configuration_id = 'configuration_id_example' # str | The ID of the Configuration object to access.
    put_configurations_id_request = nylas_python_sdk.PutConfigurationsIdRequest() # PutConfigurationsIdRequest |  (optional)

    try:
        # Update Configuration
        api_response = await api_instance.put_configurations_id(grant_id, configuration_id, put_configurations_id_request=put_configurations_id_request)
        print("The response of ConfigurationsApi->put_configurations_id:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling ConfigurationsApi->put_configurations_id: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **grant_id** | **str**| ID of the grant to access. You can also use the email address associated with the grant, or use &#x60;/me/&#x60; to refer to the grant associated with an access token. | 
 **configuration_id** | **str**| The ID of the Configuration object to access. | 
 **put_configurations_id_request** | [**PutConfigurationsIdRequest**](PutConfigurationsIdRequest.md)|  | [optional] 

### Return type

[**InlineObject88**](InlineObject88.md)

### Authorization

[NYLAS_API_KEY](../README.md#NYLAS_API_KEY)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | Configuration returned |  -  |
**400** | Bad Request |  -  |
**401** | Unauthorized |  -  |
**403** | Forbidden |  -  |
**404** | Not Found |  -  |
**429** | Rate limited. The provider or Nylas throttled the request. If a provider throttles a request and says how long to wait, the &#x60;Retry-After&#x60; header gives that number of seconds. When the header is missing, retry with exponential backoff. See [429 rate limit errors by provider](/docs/api/errors/400-response/#429-rate-limit-errors-by-provider). |  * Retry-After - The number of seconds to wait before retrying, rounded up. Present only when the provider, or Nylas for an Agent Account send, said how long to wait. <br>  |
**504** | Provider Failure |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

