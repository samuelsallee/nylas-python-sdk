# nylas_python_sdk.GroupEventsApi

All URIs are relative to *https://api.us.nylas.com*

Method | HTTP request | Description
------------- | ------------- | -------------
[**create_group_event**](GroupEventsApi.md#create_group_event) | **POST** /v3/grants/{grant_id}/scheduling/configurations/{configuration_id}/group-events | Create group event
[**delete_group_event**](GroupEventsApi.md#delete_group_event) | **DELETE** /v3/grants/{grant_id}/scheduling/configurations/{configuration_id}/group-events/{event_id} | Delete a group event
[**get_group_events**](GroupEventsApi.md#get_group_events) | **GET** /v3/grants/{grant_id}/scheduling/configurations/{configuration_id}/group-events | Get all group events
[**import_group_events**](GroupEventsApi.md#import_group_events) | **POST** /v3/grants/{grant_id}/scheduling/configurations/{configuration_id}/import-group-events | Import group events
[**put_group_event**](GroupEventsApi.md#put_group_event) | **PUT** /v3/grants/{grant_id}/scheduling/configurations/{configuration_id}/group-events/{event_id} | Update a group event
[**validate_time_slot**](GroupEventsApi.md#validate_time_slot) | **POST** /v3/scheduling/configurations/{configuration_id}/group-events/validate-timeslot | Validate time slot


# **create_group_event**
> InlineObject90 create_group_event(grant_id, configuration_id, create_group_event_request=create_group_event_request)

**Synchronous variant:** `create_group_event_sync(...)` — same parameters and return type, but blocks until completion instead of requiring `await`.

Create group event

Creates a group event in the specified Configuration.

### Example

* Bearer (NYLAS_API_KEY) Authentication (NYLAS_API_KEY):

```python
import nylas_python_sdk
from nylas_python_sdk.models.create_group_event_request import CreateGroupEventRequest
from nylas_python_sdk.models.inline_object90 import InlineObject90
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
    api_instance = nylas_python_sdk.GroupEventsApi(api_client)
    grant_id = 'grant_id_example' # str | The ID of the grant to access. Use `/me/` to refer to the grant associated with an access token.
    configuration_id = 'configuration_id_example' # str | The ID of the Configuration object to access.
    create_group_event_request = nylas_python_sdk.CreateGroupEventRequest() # CreateGroupEventRequest | Create a group event (optional)

    try:
        # Create group event
        api_response = await api_instance.create_group_event(grant_id, configuration_id, create_group_event_request=create_group_event_request)
        print("The response of GroupEventsApi->create_group_event:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling GroupEventsApi->create_group_event: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **grant_id** | **str**| The ID of the grant to access. Use &#x60;/me/&#x60; to refer to the grant associated with an access token. | 
 **configuration_id** | **str**| The ID of the Configuration object to access. | 
 **create_group_event_request** | [**CreateGroupEventRequest**](CreateGroupEventRequest.md)| Create a group event | [optional] 

### Return type

[**InlineObject90**](InlineObject90.md)

### Authorization

[NYLAS_API_KEY](../README.md#NYLAS_API_KEY)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | Group event returned |  -  |
**400** | Bad Request |  -  |
**401** | Unauthorized |  -  |
**403** | Forbidden |  -  |
**404** | Not Found |  -  |
**429** | Rate limited. The provider or Nylas throttled the request. If a provider throttles a request and says how long to wait, the &#x60;Retry-After&#x60; header gives that number of seconds. When the header is missing, retry with exponential backoff. See [429 rate limit errors by provider](/docs/api/errors/400-response/#429-rate-limit-errors-by-provider). |  * Retry-After - The number of seconds to wait before retrying, rounded up. Present only when the provider, or Nylas for an Agent Account send, said how long to wait. <br>  |
**504** | Provider Failure |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **delete_group_event**
> DeleteBookingsId200Response delete_group_event(calendar_id, grant_id, configuration_id, event_id)

**Synchronous variant:** `delete_group_event_sync(...)` — same parameters and return type, but blocks until completion instead of requiring `await`.

Delete a group event

Deletes the specified group event.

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
    api_instance = nylas_python_sdk.GroupEventsApi(api_client)
    calendar_id = 'calendar_id_example' # str | The ID of the calendar that holds the group event.
    grant_id = 'grant_id_example' # str | The ID of the grant to access. Use `/me/` to refer to the grant associated with an access token.
    configuration_id = 'configuration_id_example' # str | The ID of the Configuration object to access.
    event_id = 'event_id_example' # str | The ID of the group event to access.

    try:
        # Delete a group event
        api_response = await api_instance.delete_group_event(calendar_id, grant_id, configuration_id, event_id)
        print("The response of GroupEventsApi->delete_group_event:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling GroupEventsApi->delete_group_event: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **calendar_id** | **str**| The ID of the calendar that holds the group event. | 
 **grant_id** | **str**| The ID of the grant to access. Use &#x60;/me/&#x60; to refer to the grant associated with an access token. | 
 **configuration_id** | **str**| The ID of the Configuration object to access. | 
 **event_id** | **str**| The ID of the group event to access. | 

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

# **get_group_events**
> InlineObject89 get_group_events(calendar_id, start_time, end_time, grant_id, configuration_id, show_all=show_all)

**Synchronous variant:** `get_group_events_sync(...)` — same parameters and return type, but blocks until completion instead of requiring `await`.

Get all group events

Returns all group events within the given time range, from the specified Configuration. Each item
in `data` contains the `event` object and, for group events, a `group_event_info` object. This
endpoint doesn't paginate results.

### Example

* Bearer (NYLAS_API_KEY) Authentication (NYLAS_API_KEY):

```python
import nylas_python_sdk
from nylas_python_sdk.models.inline_object89 import InlineObject89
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
    api_instance = nylas_python_sdk.GroupEventsApi(api_client)
    calendar_id = 'calendar_id_example' # str | Filter for the specified calendar ID.  (Not supported for iCloud) You can use `primary` to query the user's primary calendar.  For an [Agent Account](/docs/v3/agent-accounts/calendars/#address-the-primary-calendar-in-calendar_id), you can also pass the account's own email address, in any letter case, to query its primary calendar. Any other email address returns a `400` error.
    start_time = 56 # int | Filter for events that start at or after the specified time, in seconds using the Unix timestamp format. For example, if you filter for events that start at 9:00a.m. and the calendar includes an event that runs from 8:30–9:30a.m., Nylas returns that event.
    end_time = 56 # int | Filter for events that end at or before the specified time, in seconds using the Unix timestamp format. For example, if you filter for events that end at 5:00p.m. and the calendar includes an event that runs from 4:30–5:30p.m., Nylas returns that event.
    grant_id = 'grant_id_example' # str | The ID of the grant to access. Use `/me/` to refer to the grant associated with an access token.
    configuration_id = 'configuration_id_example' # str | The ID of the Configuration object to access.
    show_all = False # bool | When `true`, Nylas also returns the events in the time range that aren't group events. Those items don't include `group_event_info`. (optional) (default to False)

    try:
        # Get all group events
        api_response = await api_instance.get_group_events(calendar_id, start_time, end_time, grant_id, configuration_id, show_all=show_all)
        print("The response of GroupEventsApi->get_group_events:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling GroupEventsApi->get_group_events: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **calendar_id** | **str**| Filter for the specified calendar ID.  (Not supported for iCloud) You can use &#x60;primary&#x60; to query the user&#39;s primary calendar.  For an [Agent Account](/docs/v3/agent-accounts/calendars/#address-the-primary-calendar-in-calendar_id), you can also pass the account&#39;s own email address, in any letter case, to query its primary calendar. Any other email address returns a &#x60;400&#x60; error. | 
 **start_time** | **int**| Filter for events that start at or after the specified time, in seconds using the Unix timestamp format. For example, if you filter for events that start at 9:00a.m. and the calendar includes an event that runs from 8:30–9:30a.m., Nylas returns that event. | 
 **end_time** | **int**| Filter for events that end at or before the specified time, in seconds using the Unix timestamp format. For example, if you filter for events that end at 5:00p.m. and the calendar includes an event that runs from 4:30–5:30p.m., Nylas returns that event. | 
 **grant_id** | **str**| The ID of the grant to access. Use &#x60;/me/&#x60; to refer to the grant associated with an access token. | 
 **configuration_id** | **str**| The ID of the Configuration object to access. | 
 **show_all** | **bool**| When &#x60;true&#x60;, Nylas also returns the events in the time range that aren&#39;t group events. Those items don&#39;t include &#x60;group_event_info&#x60;. | [optional] [default to False]

### Return type

[**InlineObject89**](InlineObject89.md)

### Authorization

[NYLAS_API_KEY](../README.md#NYLAS_API_KEY)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | Group events returned |  -  |
**400** | Bad Request |  -  |
**401** | Unauthorized |  -  |
**403** | Forbidden |  -  |
**404** | Not Found |  -  |
**429** | Rate limited. The provider or Nylas throttled the request. If a provider throttles a request and says how long to wait, the &#x60;Retry-After&#x60; header gives that number of seconds. When the header is missing, retry with exponential backoff. See [429 rate limit errors by provider](/docs/api/errors/400-response/#429-rate-limit-errors-by-provider). |  * Retry-After - The number of seconds to wait before retrying, rounded up. Present only when the provider, or Nylas for an Agent Account send, said how long to wait. <br>  |
**504** | Provider Failure |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **import_group_events**
> InlineObject91 import_group_events(grant_id, configuration_id, import_group_events_request_inner=import_group_events_request_inner)

**Synchronous variant:** `import_group_events_sync(...)` — same parameters and return type, but blocks until completion instead of requiring `await`.

Import group events

Imports existing events to your group events Configuration. You can import up to 20 events per
request.

### Example

* Bearer (NYLAS_API_KEY) Authentication (NYLAS_API_KEY):

```python
import nylas_python_sdk
from nylas_python_sdk.models.import_group_events_request_inner import ImportGroupEventsRequestInner
from nylas_python_sdk.models.inline_object91 import InlineObject91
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
    api_instance = nylas_python_sdk.GroupEventsApi(api_client)
    grant_id = 'grant_id_example' # str | The ID of the grant to access. Use `/me/` to refer to the grant associated with an access token.
    configuration_id = 'configuration_id_example' # str | The ID of the Configuration object to access.
    import_group_events_request_inner = [nylas_python_sdk.ImportGroupEventsRequestInner()] # List[ImportGroupEventsRequestInner] | Import group event (optional)

    try:
        # Import group events
        api_response = await api_instance.import_group_events(grant_id, configuration_id, import_group_events_request_inner=import_group_events_request_inner)
        print("The response of GroupEventsApi->import_group_events:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling GroupEventsApi->import_group_events: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **grant_id** | **str**| The ID of the grant to access. Use &#x60;/me/&#x60; to refer to the grant associated with an access token. | 
 **configuration_id** | **str**| The ID of the Configuration object to access. | 
 **import_group_events_request_inner** | [**List[ImportGroupEventsRequestInner]**](ImportGroupEventsRequestInner.md)| Import group event | [optional] 

### Return type

[**InlineObject91**](InlineObject91.md)

### Authorization

[NYLAS_API_KEY](../README.md#NYLAS_API_KEY)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | Group events imported |  -  |
**400** | Bad Request |  -  |
**401** | Unauthorized |  -  |
**403** | Forbidden |  -  |
**404** | Not Found |  -  |
**429** | Rate limited. The provider or Nylas throttled the request. If a provider throttles a request and says how long to wait, the &#x60;Retry-After&#x60; header gives that number of seconds. When the header is missing, retry with exponential backoff. See [429 rate limit errors by provider](/docs/api/errors/400-response/#429-rate-limit-errors-by-provider). |  * Retry-After - The number of seconds to wait before retrying, rounded up. Present only when the provider, or Nylas for an Agent Account send, said how long to wait. <br>  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **put_group_event**
> InlineObject90 put_group_event(grant_id, configuration_id, event_id, put_group_event_request=put_group_event_request)

**Synchronous variant:** `put_group_event_sync(...)` — same parameters and return type, but blocks until completion instead of requiring `await`.

Update a group event

Updates the specified group event.

Nylas updates only the fields that you include in your request. Fields that you leave out keep
their current values. Nylas adds the participants in your request to the event's existing
participants, and doesn't remove existing participants.

### Example

* Bearer (NYLAS_API_KEY) Authentication (NYLAS_API_KEY):

```python
import nylas_python_sdk
from nylas_python_sdk.models.inline_object90 import InlineObject90
from nylas_python_sdk.models.put_group_event_request import PutGroupEventRequest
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
    api_instance = nylas_python_sdk.GroupEventsApi(api_client)
    grant_id = 'grant_id_example' # str | The ID of the grant to access. Use `/me/` to refer to the grant associated with an access token.
    configuration_id = 'configuration_id_example' # str | The ID of the Configuration object to access.
    event_id = 'event_id_example' # str | The ID of the group event to access.
    put_group_event_request = nylas_python_sdk.PutGroupEventRequest() # PutGroupEventRequest | Update a group event (optional)

    try:
        # Update a group event
        api_response = await api_instance.put_group_event(grant_id, configuration_id, event_id, put_group_event_request=put_group_event_request)
        print("The response of GroupEventsApi->put_group_event:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling GroupEventsApi->put_group_event: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **grant_id** | **str**| The ID of the grant to access. Use &#x60;/me/&#x60; to refer to the grant associated with an access token. | 
 **configuration_id** | **str**| The ID of the Configuration object to access. | 
 **event_id** | **str**| The ID of the group event to access. | 
 **put_group_event_request** | [**PutGroupEventRequest**](PutGroupEventRequest.md)| Update a group event | [optional] 

### Return type

[**InlineObject90**](InlineObject90.md)

### Authorization

[NYLAS_API_KEY](../README.md#NYLAS_API_KEY)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | Group event returned |  -  |
**400** | Bad Request |  -  |
**401** | Unauthorized |  -  |
**403** | Forbidden |  -  |
**404** | Not Found |  -  |
**429** | Rate limited. The provider or Nylas throttled the request. If a provider throttles a request and says how long to wait, the &#x60;Retry-After&#x60; header gives that number of seconds. When the header is missing, retry with exponential backoff. See [429 rate limit errors by provider](/docs/api/errors/400-response/#429-rate-limit-errors-by-provider). |  * Retry-After - The number of seconds to wait before retrying, rounded up. Present only when the provider, or Nylas for an Agent Account send, said how long to wait. <br>  |
**504** | Provider Failure |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **validate_time_slot**
> InlineObject92 validate_time_slot(configuration_id, validate_time_slot_request=validate_time_slot_request)

**Synchronous variant:** `validate_time_slot_sync(...)` — same parameters and return type, but blocks until completion instead of requiring `await`.

Validate time slot

Validates whether the selected group event time slot is still valid. Nylas returns a `200`
response when the time slot is valid.

Nylas returns a `400` error with one of the following messages when the time slot is no longer
valid:

- `Event was rescheduled`: The event's start or end time doesn't match the `start_time` and
  `end_time` in your request.
- `Event is full`: The event has no remaining capacity.
- `Event occurrence cancelled`: The occurrence of the recurring event was cancelled.

If `event_id` is missing or doesn't match a group event in the Configuration, Nylas returns a
`404` error with the message `Event not found`.

### Example

* Bearer (NYLAS_API_KEY) Authentication (NYLAS_API_KEY):

```python
import nylas_python_sdk
from nylas_python_sdk.models.inline_object92 import InlineObject92
from nylas_python_sdk.models.validate_time_slot_request import ValidateTimeSlotRequest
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
    api_instance = nylas_python_sdk.GroupEventsApi(api_client)
    configuration_id = 'configuration_id_example' # str | The ID of the Configuration object to access.
    validate_time_slot_request = nylas_python_sdk.ValidateTimeSlotRequest() # ValidateTimeSlotRequest | Validate time slot (optional)

    try:
        # Validate time slot
        api_response = await api_instance.validate_time_slot(configuration_id, validate_time_slot_request=validate_time_slot_request)
        print("The response of GroupEventsApi->validate_time_slot:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling GroupEventsApi->validate_time_slot: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **configuration_id** | **str**| The ID of the Configuration object to access. | 
 **validate_time_slot_request** | [**ValidateTimeSlotRequest**](ValidateTimeSlotRequest.md)| Validate time slot | [optional] 

### Return type

[**InlineObject92**](InlineObject92.md)

### Authorization

[NYLAS_API_KEY](../README.md#NYLAS_API_KEY)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | Time slot validated |  -  |
**400** | Bad Request |  -  |
**401** | Unauthorized |  -  |
**403** | Forbidden |  -  |
**404** | Not Found |  -  |
**429** | Rate limited. The provider or Nylas throttled the request. If a provider throttles a request and says how long to wait, the &#x60;Retry-After&#x60; header gives that number of seconds. When the header is missing, retry with exponential backoff. See [429 rate limit errors by provider](/docs/api/errors/400-response/#429-rate-limit-errors-by-provider). |  * Retry-After - The number of seconds to wait before retrying, rounded up. Present only when the provider, or Nylas for an Agent Account send, said how long to wait. <br>  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

