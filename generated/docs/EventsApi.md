# nylas_python_sdk.EventsApi

All URIs are relative to *https://api.us.nylas.com*

Method | HTTP request | Description
------------- | ------------- | -------------
[**batch_events**](EventsApi.md#batch_events) | **POST** /v3/grants/{grant_id}/events/batch | Create, update, and delete events in a batch
[**create_event**](EventsApi.md#create_event) | **POST** /v3/grants/{grant_id}/events | Create an event
[**delete_events_id**](EventsApi.md#delete_events_id) | **DELETE** /v3/grants/{grant_id}/events/{event_id} | Delete an event
[**get_all_events**](EventsApi.md#get_all_events) | **GET** /v3/grants/{grant_id}/events | Return all events
[**get_events_id**](EventsApi.md#get_events_id) | **GET** /v3/grants/{grant_id}/events/{event_id} | Return an event
[**import_events**](EventsApi.md#import_events) | **GET** /v3/grants/{grant_id}/events/import | Import events
[**put_events_id**](EventsApi.md#put_events_id) | **PUT** /v3/grants/{grant_id}/events/{event_id} | Update an event
[**send_rsvp**](EventsApi.md#send_rsvp) | **POST** /v3/grants/{grant_id}/events/{event_id}/send-rsvp | Send RSVP


# **batch_events**
> InlineObject55 batch_events(calendar_id, grant_id, event_batch_request, select=select, notify_participants=notify_participants, tentative_as_busy=tentative_as_busy)

**Synchronous variant:** `batch_events_sync(...)` — same parameters and return type, but blocks until completion instead of requiring `await`.

Create, update, and delete events in a batch

Creates, updates, and deletes up to 50 events in one request. Only Google and Microsoft grants
are supported.

Each operation in `operations` uses the same body as the
[Create an event](/docs/reference/api/events/create-event/) or
[Update an event](/docs/reference/api/events/put-events-id/) request, and returns the same
event or error that the single-event request returns. The query parameters apply to every
operation.

The response is `200` when every operation succeeds and `207` when one or more fail. Nylas
doesn't roll back the operations that succeeded. `data[i]` is always the result of
`operations[i]`.

### Request rules

Nylas returns a `400` error and runs none of the operations when a request breaks one of these
rules:

- `operations` has 1 to 50 items.
- A `create` operation has a `body`. An `update` operation has an `event_id` and a `body`. A
  `delete` operation has an `event_id`.
- An `event_id` appears in only one operation.
- An `event_id` doesn't contain `/`, `?`, `#`, `%`, `\`, whitespace, or control characters,
  and isn't made up only of dots.
- (Google only) A recurring series and one of its occurrences aren't in the same request.
  Several occurrences of the same series are allowed.
- (Microsoft only) `notify_participants` isn't `false`.

### Retry failed operations

Retry only the operations that failed, and check each result before you retry it:

- `provider_event_created: true` means the provider created the event before a later step
  failed. Don't retry the operation, because a retry creates a duplicate event.
- A `429` or `503` result with a message that starts with `Not attempted` means Nylas didn't
  send the operation to the provider. It's safe to retry. Wait `retry_after` seconds first
  when the result includes it.
- Any other `429` result means the provider rate-limited the operation and didn't run it.
  Retry it with exponential backoff. Google often doesn't return `retry_after`.

When the provider rate-limits an operation, Nylas doesn't send the operations that haven't
started. Nylas also doesn't start an operation when fewer than 10 seconds of the 90-second
request timeout remain.

### Response time

A batch of 50 operations can take up to about a minute, and updates take longest. Set your
HTTP client's timeout above 90 seconds. If the connection drops before you get a response,
some operations might already have run, so check the calendar before you send the batch
again.

### Provider rate limits

Each operation counts against the provider's rate limits in the same way as a single-event
request. A batch reduces the number of requests you make to Nylas. It doesn't reduce the
provider quota you use.

### Example

* Bearer (NYLAS_ACCESS_TOKEN) Authentication (ACCESS_TOKEN):
* Bearer (NYLAS_API_KEY) Authentication (NYLAS_API_KEY):

```python
import nylas_python_sdk
from nylas_python_sdk.models.event_batch_request import EventBatchRequest
from nylas_python_sdk.models.inline_object55 import InlineObject55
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
    api_instance = nylas_python_sdk.EventsApi(api_client)
    calendar_id = 'calendar_id_example' # str | The ID of the calendar that every operation in the request applies to. You can use `primary` for the user's primary calendar.
    grant_id = 'grant_id_example' # str | ID of the grant to access. Use `/me/` to refer to the grant associated with an access token.
    event_batch_request = {"operations":[{"method":"create","body":{"title":"Annual Philosophy Club Meeting","when":{"start_time":1798794000,"end_time":1798797600}}},{"method":"update","event_id":"<EVENT_ID_TO_UPDATE>","body":{"title":"Philosophy Club Meeting (moved)"}},{"method":"delete","event_id":"<EVENT_ID_TO_DELETE>"}]} # EventBatchRequest | 
    select = 'select_example' # str | Specify fields that you want Nylas to return, as a comma-separated list (for example, `select=id,updated_at`). This allows you to receive only the portion of object data that you're interested in. You can use `select` to optimize response size and reduce latency by limiting queries to only the information that you need. (optional)
    notify_participants = True # bool | When `true`, the provider emails participants about each change. Set to `false` to make the changes without notifying participants.  Microsoft returns a `400` error for `notify_participants=false`, and Nylas runs none of the operations. (optional) (default to True)
    tentative_as_busy = True # bool | (Microsoft and EWS only) When `true`, Nylas treats tentative events as busy. (optional) (default to True)

    try:
        # Create, update, and delete events in a batch
        api_response = await api_instance.batch_events(calendar_id, grant_id, event_batch_request, select=select, notify_participants=notify_participants, tentative_as_busy=tentative_as_busy)
        print("The response of EventsApi->batch_events:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling EventsApi->batch_events: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **calendar_id** | **str**| The ID of the calendar that every operation in the request applies to. You can use &#x60;primary&#x60; for the user&#39;s primary calendar. | 
 **grant_id** | **str**| ID of the grant to access. Use &#x60;/me/&#x60; to refer to the grant associated with an access token. | 
 **event_batch_request** | [**EventBatchRequest**](EventBatchRequest.md)|  | 
 **select** | **str**| Specify fields that you want Nylas to return, as a comma-separated list (for example, &#x60;select&#x3D;id,updated_at&#x60;). This allows you to receive only the portion of object data that you&#39;re interested in. You can use &#x60;select&#x60; to optimize response size and reduce latency by limiting queries to only the information that you need. | [optional] 
 **notify_participants** | **bool**| When &#x60;true&#x60;, the provider emails participants about each change. Set to &#x60;false&#x60; to make the changes without notifying participants.  Microsoft returns a &#x60;400&#x60; error for &#x60;notify_participants&#x3D;false&#x60;, and Nylas runs none of the operations. | [optional] [default to True]
 **tentative_as_busy** | **bool**| (Microsoft and EWS only) When &#x60;true&#x60;, Nylas treats tentative events as busy. | [optional] [default to True]

### Return type

[**InlineObject55**](InlineObject55.md)

### Authorization

[ACCESS_TOKEN](../README.md#ACCESS_TOKEN), [NYLAS_API_KEY](../README.md#NYLAS_API_KEY)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | Every operation succeeded. |  -  |
**207** | One or more operations failed. Nylas returns &#x60;207&#x60; even when every operation fails. Check the &#x60;status&#x60; of each result. |  -  |
**400** | The request is invalid. Nylas ran none of the operations. |  -  |
**401** | Unauthorized |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **create_event**
> InlineObject54 create_event(calendar_id, grant_id, select=select, notify_participants=notify_participants, tentative_as_busy=tentative_as_busy, event_create=event_create)

**Synchronous variant:** `create_event_sync(...)` — same parameters and return type, but blocks until completion instead of requiring `await`.

Create an event

Creates an event.

Agent Account grants return `201 Created`. All other grants return `200 OK`.

Agent Account grants ignore the `select` query parameter and return the full Event object.

### Microsoft limitations

Microsoft always sends email notifications about changes to events. If you set
`notify_participants=false` on a Microsoft grant, Nylas returns a `400` error.

### iCloud limitations

- iCloud ignores the `notify_participants` field and always sends email notifications about changes
to events.
- Email addresses that are registered with iCloud will not receive `notify_participants`
notifications containing the event. These events are automatically added to the iCloud calendar.
- Participants' information might be replaced by their iCloud alias. For example, if the organizer's
email address is `example@icloud.com` and their iCloud account was registered with
`example@gmail.com`, you might encounter cases where `example@icloud.com` is replaced with
`example@gmail.com`.

### Example

* Bearer (NYLAS_ACCESS_TOKEN) Authentication (ACCESS_TOKEN):
* Bearer (NYLAS_API_KEY) Authentication (NYLAS_API_KEY):

```python
import nylas_python_sdk
from nylas_python_sdk.models.event_create import EventCreate
from nylas_python_sdk.models.inline_object54 import InlineObject54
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
    api_instance = nylas_python_sdk.EventsApi(api_client)
    calendar_id = 'calendar_id_example' # str | Filter for the specified calendar ID.  (Not supported for iCloud) You can use `primary` to query the user's primary calendar.  For an [Agent Account](/docs/v3/agent-accounts/calendars/#address-the-primary-calendar-in-calendar_id), you can also pass the account's own email address, in any letter case, to query its primary calendar. Any other email address returns a `400` error.
    grant_id = 'nyla@example.com' # str | ID of the grant to access. You can also use the email address associated with the grant, or use `/me/` to refer to the grant associated with an access token.
    select = 'select_example' # str | Specify fields that you want Nylas to return, as a comma-separated list (for example, `select=id,updated_at`). This allows you to receive only the portion of object data that you're interested in. You can use `select` to optimize response size and reduce latency by limiting queries to only the information that you need. (optional)
    notify_participants = True # bool | When `true`, the provider emails participants about the change. Set to `false` to make the change without notifying participants.  Microsoft returns a `400` error for `notify_participants=false`. iCloud ignores the setting and always notifies participants. (optional) (default to True)
    tentative_as_busy = True # bool | (Microsoft and EWS only) When `true`, Nylas treats tentative events as busy. (optional) (default to True)
    event_create = nylas_python_sdk.EventCreate() # EventCreate |  (optional)

    try:
        # Create an event
        api_response = await api_instance.create_event(calendar_id, grant_id, select=select, notify_participants=notify_participants, tentative_as_busy=tentative_as_busy, event_create=event_create)
        print("The response of EventsApi->create_event:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling EventsApi->create_event: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **calendar_id** | **str**| Filter for the specified calendar ID.  (Not supported for iCloud) You can use &#x60;primary&#x60; to query the user&#39;s primary calendar.  For an [Agent Account](/docs/v3/agent-accounts/calendars/#address-the-primary-calendar-in-calendar_id), you can also pass the account&#39;s own email address, in any letter case, to query its primary calendar. Any other email address returns a &#x60;400&#x60; error. | 
 **grant_id** | **str**| ID of the grant to access. You can also use the email address associated with the grant, or use &#x60;/me/&#x60; to refer to the grant associated with an access token. | 
 **select** | **str**| Specify fields that you want Nylas to return, as a comma-separated list (for example, &#x60;select&#x3D;id,updated_at&#x60;). This allows you to receive only the portion of object data that you&#39;re interested in. You can use &#x60;select&#x60; to optimize response size and reduce latency by limiting queries to only the information that you need. | [optional] 
 **notify_participants** | **bool**| When &#x60;true&#x60;, the provider emails participants about the change. Set to &#x60;false&#x60; to make the change without notifying participants.  Microsoft returns a &#x60;400&#x60; error for &#x60;notify_participants&#x3D;false&#x60;. iCloud ignores the setting and always notifies participants. | [optional] [default to True]
 **tentative_as_busy** | **bool**| (Microsoft and EWS only) When &#x60;true&#x60;, Nylas treats tentative events as busy. | [optional] [default to True]
 **event_create** | [**EventCreate**](EventCreate.md)|  | [optional] 

### Return type

[**InlineObject54**](InlineObject54.md)

### Authorization

[ACCESS_TOKEN](../README.md#ACCESS_TOKEN), [NYLAS_API_KEY](../README.md#NYLAS_API_KEY)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | Event Response |  -  |
**201** | Event Response |  -  |
**400** | Bad Request |  -  |
**401** | Unauthorized |  -  |
**403** | Forbidden |  -  |
**429** | Rate limited. The provider or Nylas throttled the request. If a provider throttles a request and says how long to wait, the &#x60;Retry-After&#x60; header gives that number of seconds. When the header is missing, retry with exponential backoff. See [429 rate limit errors by provider](/docs/api/errors/400-response/#429-rate-limit-errors-by-provider). |  * Retry-After - The number of seconds to wait before retrying, rounded up. Present only when the provider, or Nylas for an Agent Account send, said how long to wait. <br>  |
**504** | Provider Failure |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **delete_events_id**
> DeleteBookingsId200Response delete_events_id(calendar_id, grant_id, event_id, notify_participants=notify_participants)

**Synchronous variant:** `delete_events_id_sync(...)` — same parameters and return type, but blocks until completion instead of requiring `await`.

Delete an event

Delete the specified event.

Google sends deleted events to the "Trash" folder, and you can read them for a period of time using
the `show_cancelled` query parameter.

Microsoft deletes events immediately.

### Example

* Bearer (NYLAS_ACCESS_TOKEN) Authentication (ACCESS_TOKEN):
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
    api_instance = nylas_python_sdk.EventsApi(api_client)
    calendar_id = 'calendar_id_example' # str | The calendar ID of the event.  For Microsoft, we do not validate whether the given calendar ID matches the real calendar ID of the event. This is due to a limitation of the Microsoft Graph API.  (Not supported for iCloud) You can use `primary` to query the user's primary calendar.  For an [Agent Account](/docs/v3/agent-accounts/calendars/#address-the-primary-calendar-in-calendar_id), you can also pass the account's own email address, in any letter case, to query its primary calendar. Any other email address returns a `400` error.
    grant_id = 'leyah@example.com' # str | ID of the grant to access. You can also use the email address associated with the grant, or use `/me/` to refer to the grant associated with an access token.
    event_id = 'event_id_example' # str | ID of the event to access. Nylas recommends you URL-encode this field, or you might receive a [`404` error](/docs/api/errors/400-response/) if the ID contains special characters (for example, `#`).
    notify_participants = True # bool | When `true`, the provider emails participants about the change. Set to `false` to make the change without notifying participants.  Microsoft returns a `400` error for `notify_participants=false`. iCloud ignores the setting and always notifies participants. (optional) (default to True)

    try:
        # Delete an event
        api_response = await api_instance.delete_events_id(calendar_id, grant_id, event_id, notify_participants=notify_participants)
        print("The response of EventsApi->delete_events_id:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling EventsApi->delete_events_id: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **calendar_id** | **str**| The calendar ID of the event.  For Microsoft, we do not validate whether the given calendar ID matches the real calendar ID of the event. This is due to a limitation of the Microsoft Graph API.  (Not supported for iCloud) You can use &#x60;primary&#x60; to query the user&#39;s primary calendar.  For an [Agent Account](/docs/v3/agent-accounts/calendars/#address-the-primary-calendar-in-calendar_id), you can also pass the account&#39;s own email address, in any letter case, to query its primary calendar. Any other email address returns a &#x60;400&#x60; error. | 
 **grant_id** | **str**| ID of the grant to access. You can also use the email address associated with the grant, or use &#x60;/me/&#x60; to refer to the grant associated with an access token. | 
 **event_id** | **str**| ID of the event to access. Nylas recommends you URL-encode this field, or you might receive a [&#x60;404&#x60; error](/docs/api/errors/400-response/) if the ID contains special characters (for example, &#x60;#&#x60;). | 
 **notify_participants** | **bool**| When &#x60;true&#x60;, the provider emails participants about the change. Set to &#x60;false&#x60; to make the change without notifying participants.  Microsoft returns a &#x60;400&#x60; error for &#x60;notify_participants&#x3D;false&#x60;. iCloud ignores the setting and always notifies participants. | [optional] [default to True]

### Return type

[**DeleteBookingsId200Response**](DeleteBookingsId200Response.md)

### Authorization

[ACCESS_TOKEN](../README.md#ACCESS_TOKEN), [NYLAS_API_KEY](../README.md#NYLAS_API_KEY)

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

# **get_all_events**
> InlineObject53 get_all_events(calendar_id, grant_id, attendees=attendees, busy=busy, description=description, end=end, event_type=event_type, expand_recurring=expand_recurring, ical_uid=ical_uid, limit=limit, location=location, master_event_id=master_event_id, metadata_pair=metadata_pair, page_token=page_token, select=select, show_cancelled=show_cancelled, start=start, tentative_as_busy=tentative_as_busy, title=title, updated_after=updated_after, updated_before=updated_before)

**Synchronous variant:** `get_all_events_sync(...)` — same parameters and return type, but blocks until completion instead of requiring `await`.

Return all events

Returns all events on the user's calendars.

Agent Account grants ignore the `select` query parameter and return full Event objects.

### Example

* Bearer (NYLAS_ACCESS_TOKEN) Authentication (ACCESS_TOKEN):
* Bearer (NYLAS_API_KEY) Authentication (NYLAS_API_KEY):

```python
import nylas_python_sdk
from nylas_python_sdk.models.inline_object53 import InlineObject53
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
    api_instance = nylas_python_sdk.EventsApi(api_client)
    calendar_id = 'calendar_id_example' # str | Filter for the specified calendar ID.  (Not supported for iCloud) You can use `primary` to query the user's primary calendar.  For an [Agent Account](/docs/v3/agent-accounts/calendars/#address-the-primary-calendar-in-calendar_id), you can also pass the account's own email address, in any letter case, to query its primary calendar. Any other email address returns a `400` error.
    grant_id = 'nyla@example.com' # str | ID of the grant to access. You can also use the email address associated with the grant, or use `/me/` to refer to the grant associated with an access token.
    attendees = 'attendees_example' # str | (Not supported for Agent Accounts or virtual calendars) Filter for events that include the specified attendees. This parameter accepts a comma-delimited list of email addresses. (optional)
    busy = True # bool | (Not supported for iCloud) Filter for events with the specified `busy` status. (optional)
    description = 'description_example' # str | Filter for events matching the specified description. The filter is case insensitive and will match partial descriptions. (optional)
    end = 56 # int | Filter for events that end at or before the specified time, in seconds using the Unix timestamp format. For example, if you filter for events that end at 5:00p.m., and the calendar includes an event that runs from 4:30–5:30p.m., Nylas returns that event.  Defaults to one month from the time you make the request.  The `end` value cannot be earlier than `start`. For iCloud accounts, the difference between `start` and `end` can't be greater than one year. (optional)
    event_type = 'event_type_example' # str | (Google only) Filter for events with the specified event type. You can pass this query parameter multiple times to select or exclude multiple event types. For example, `event_type=default&event_type=outOfOffice` returns all events that are default or `OOO`, and excludes any events that are `focusTime` or that have a `workingLocation`.  If you don't specify an event type, Nylas uses `default` to filter for regular events that don't have another specific type. (optional)
    expand_recurring = True # bool | When `true`, Nylas returns all recurring events within the specified time range, including individual occurrences of the recurring event. Otherwise, Nylas only returns the parent event and any event overrides (individual occurrences that have been edited) in the time range.  Use `false` when your application needs series parents with their recurrence rules and edited occurrences instead of every occurrence. This parameter remains supported and defaults to `true`. To import and synchronize a time window, see [Import Events](/docs/reference/api/events/import-events/). By default, Google Import returns expanded occurrences without series parents or recurrence rules. Set `recurrence_mode=series` on Import Events if you need its series representation instead. (optional) (default to True)
    ical_uid = 'ical_uid_example' # str | (Not supported for iCloud) Filter for events with the specified `ical_uid`. You _cannot_ apply other filters if you use this parameter. (optional)
    limit = 50 # int | The maximum number of objects to return. See [Pagination](/docs/reference/api/#pagination) for more information. (optional) (default to 50)
    location = 'location_example' # str | Filter for events with the specified location. The filter is case insensitive and will match partial locations. (optional)
    master_event_id = 'master_event_id_example' # str | (Not supported for iCloud) Filter for instances of recurring events with the specified `master_event_id`.  `master_event_id` is _not_ respected by metadata filtering.  When using `master_event_id` to fetch recurring events with a Google grant, the order of the results will not be sorted chronologically. Instead, Nylas returns the unchanged occurrences first, followed by the modified occurrences. For example, if you have a recurring event with the following occurrences: - 2025-01-01 - 2025-01-02 - 2025-01-03  But you modify the time of the second occurrence to 2025-01-02, the results will be: - 2025-01-01 - 2025-01-03 - 2025-01-02 (modified) (optional)
    metadata_pair = 'metadata_pair_example' # str | Pass one indexed metadata key/value pair (for example, `?metadata_pair=key1:value`) to search for objects. The key must be `key1`, `key2`, `key3`, `key4`, or `key5`. See [Metadata](/docs/reference/api/#metadata) for more information. (optional)
    page_token = 'page_token_example' # str | An identifier that specifies which page of data to return. You can get this value from the `next_cursor` response field. See [Pagination](/docs/reference/api/#pagination) for more information. (optional)
    select = 'select_example' # str | Specify fields that you want Nylas to return, as a comma-separated list (for example, `select=id,updated_at`). This allows you to receive only the portion of object data that you're interested in. You can use `select` to optimize response size and reduce latency by limiting queries to only the information that you need. (optional)
    show_cancelled = False # bool | (Not supported for iCloud or EWS) If `true`, Nylas includes events whose `status` is `cancelled`.  Different providers have different semantics for cancelled events:  - **Google**: An event is considered cancelled after a user deletes it from their calendar, until it's eventually hard-deleted and is no longer readable. - **Microsoft**: An event is considered cancelled if the user is invited to an event and the organizer deletes it. The cancelled version of the event stays on the participants' calendars until they delete it manually. (optional) (default to False)
    start = 56 # int | Filter for events that start at or after the specified time, in seconds using the Unix timestamp format. For example, if you filter for events that start at 9:00a.m., and the calendar includes an event that runs from 8:30–9:30a.m., Nylas returns that event.  Defaults to the time that you make the request.  The `start` value cannot be later than `end`. For iCloud accounts, the difference between `start` and `end` can't be greater than one year. (optional)
    tentative_as_busy = True # bool | (Microsoft and EWS only) When `true`, Nylas treats tentative events as busy. (optional) (default to True)
    title = 'title_example' # str | Filter for events that match the specified title. The filter is case insensitive and will match partial titles. (optional)
    updated_after = 56 # int | (Google, Microsoft, and EWS only) Filter for events that have been updated after the specified time, in seconds using the Unix timestamp format.  `updated_after` is _not_ respected by metadata filtering. (optional)
    updated_before = 56 # int | (Google, Microsoft, and EWS only) Filter for events that have been updated before the specified time, in seconds using the Unix timestamp format.  `updated_before` is _not_ respected by metadata filtering. (optional)

    try:
        # Return all events
        api_response = await api_instance.get_all_events(calendar_id, grant_id, attendees=attendees, busy=busy, description=description, end=end, event_type=event_type, expand_recurring=expand_recurring, ical_uid=ical_uid, limit=limit, location=location, master_event_id=master_event_id, metadata_pair=metadata_pair, page_token=page_token, select=select, show_cancelled=show_cancelled, start=start, tentative_as_busy=tentative_as_busy, title=title, updated_after=updated_after, updated_before=updated_before)
        print("The response of EventsApi->get_all_events:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling EventsApi->get_all_events: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **calendar_id** | **str**| Filter for the specified calendar ID.  (Not supported for iCloud) You can use &#x60;primary&#x60; to query the user&#39;s primary calendar.  For an [Agent Account](/docs/v3/agent-accounts/calendars/#address-the-primary-calendar-in-calendar_id), you can also pass the account&#39;s own email address, in any letter case, to query its primary calendar. Any other email address returns a &#x60;400&#x60; error. | 
 **grant_id** | **str**| ID of the grant to access. You can also use the email address associated with the grant, or use &#x60;/me/&#x60; to refer to the grant associated with an access token. | 
 **attendees** | **str**| (Not supported for Agent Accounts or virtual calendars) Filter for events that include the specified attendees. This parameter accepts a comma-delimited list of email addresses. | [optional] 
 **busy** | **bool**| (Not supported for iCloud) Filter for events with the specified &#x60;busy&#x60; status. | [optional] 
 **description** | **str**| Filter for events matching the specified description. The filter is case insensitive and will match partial descriptions. | [optional] 
 **end** | **int**| Filter for events that end at or before the specified time, in seconds using the Unix timestamp format. For example, if you filter for events that end at 5:00p.m., and the calendar includes an event that runs from 4:30–5:30p.m., Nylas returns that event.  Defaults to one month from the time you make the request.  The &#x60;end&#x60; value cannot be earlier than &#x60;start&#x60;. For iCloud accounts, the difference between &#x60;start&#x60; and &#x60;end&#x60; can&#39;t be greater than one year. | [optional] 
 **event_type** | **str**| (Google only) Filter for events with the specified event type. You can pass this query parameter multiple times to select or exclude multiple event types. For example, &#x60;event_type&#x3D;default&amp;event_type&#x3D;outOfOffice&#x60; returns all events that are default or &#x60;OOO&#x60;, and excludes any events that are &#x60;focusTime&#x60; or that have a &#x60;workingLocation&#x60;.  If you don&#39;t specify an event type, Nylas uses &#x60;default&#x60; to filter for regular events that don&#39;t have another specific type. | [optional] 
 **expand_recurring** | **bool**| When &#x60;true&#x60;, Nylas returns all recurring events within the specified time range, including individual occurrences of the recurring event. Otherwise, Nylas only returns the parent event and any event overrides (individual occurrences that have been edited) in the time range.  Use &#x60;false&#x60; when your application needs series parents with their recurrence rules and edited occurrences instead of every occurrence. This parameter remains supported and defaults to &#x60;true&#x60;. To import and synchronize a time window, see [Import Events](/docs/reference/api/events/import-events/). By default, Google Import returns expanded occurrences without series parents or recurrence rules. Set &#x60;recurrence_mode&#x3D;series&#x60; on Import Events if you need its series representation instead. | [optional] [default to True]
 **ical_uid** | **str**| (Not supported for iCloud) Filter for events with the specified &#x60;ical_uid&#x60;. You _cannot_ apply other filters if you use this parameter. | [optional] 
 **limit** | **int**| The maximum number of objects to return. See [Pagination](/docs/reference/api/#pagination) for more information. | [optional] [default to 50]
 **location** | **str**| Filter for events with the specified location. The filter is case insensitive and will match partial locations. | [optional] 
 **master_event_id** | **str**| (Not supported for iCloud) Filter for instances of recurring events with the specified &#x60;master_event_id&#x60;.  &#x60;master_event_id&#x60; is _not_ respected by metadata filtering.  When using &#x60;master_event_id&#x60; to fetch recurring events with a Google grant, the order of the results will not be sorted chronologically. Instead, Nylas returns the unchanged occurrences first, followed by the modified occurrences. For example, if you have a recurring event with the following occurrences: - 2025-01-01 - 2025-01-02 - 2025-01-03  But you modify the time of the second occurrence to 2025-01-02, the results will be: - 2025-01-01 - 2025-01-03 - 2025-01-02 (modified) | [optional] 
 **metadata_pair** | **str**| Pass one indexed metadata key/value pair (for example, &#x60;?metadata_pair&#x3D;key1:value&#x60;) to search for objects. The key must be &#x60;key1&#x60;, &#x60;key2&#x60;, &#x60;key3&#x60;, &#x60;key4&#x60;, or &#x60;key5&#x60;. See [Metadata](/docs/reference/api/#metadata) for more information. | [optional] 
 **page_token** | **str**| An identifier that specifies which page of data to return. You can get this value from the &#x60;next_cursor&#x60; response field. See [Pagination](/docs/reference/api/#pagination) for more information. | [optional] 
 **select** | **str**| Specify fields that you want Nylas to return, as a comma-separated list (for example, &#x60;select&#x3D;id,updated_at&#x60;). This allows you to receive only the portion of object data that you&#39;re interested in. You can use &#x60;select&#x60; to optimize response size and reduce latency by limiting queries to only the information that you need. | [optional] 
 **show_cancelled** | **bool**| (Not supported for iCloud or EWS) If &#x60;true&#x60;, Nylas includes events whose &#x60;status&#x60; is &#x60;cancelled&#x60;.  Different providers have different semantics for cancelled events:  - **Google**: An event is considered cancelled after a user deletes it from their calendar, until it&#39;s eventually hard-deleted and is no longer readable. - **Microsoft**: An event is considered cancelled if the user is invited to an event and the organizer deletes it. The cancelled version of the event stays on the participants&#39; calendars until they delete it manually. | [optional] [default to False]
 **start** | **int**| Filter for events that start at or after the specified time, in seconds using the Unix timestamp format. For example, if you filter for events that start at 9:00a.m., and the calendar includes an event that runs from 8:30–9:30a.m., Nylas returns that event.  Defaults to the time that you make the request.  The &#x60;start&#x60; value cannot be later than &#x60;end&#x60;. For iCloud accounts, the difference between &#x60;start&#x60; and &#x60;end&#x60; can&#39;t be greater than one year. | [optional] 
 **tentative_as_busy** | **bool**| (Microsoft and EWS only) When &#x60;true&#x60;, Nylas treats tentative events as busy. | [optional] [default to True]
 **title** | **str**| Filter for events that match the specified title. The filter is case insensitive and will match partial titles. | [optional] 
 **updated_after** | **int**| (Google, Microsoft, and EWS only) Filter for events that have been updated after the specified time, in seconds using the Unix timestamp format.  &#x60;updated_after&#x60; is _not_ respected by metadata filtering. | [optional] 
 **updated_before** | **int**| (Google, Microsoft, and EWS only) Filter for events that have been updated before the specified time, in seconds using the Unix timestamp format.  &#x60;updated_before&#x60; is _not_ respected by metadata filtering. | [optional] 

### Return type

[**InlineObject53**](InlineObject53.md)

### Authorization

[ACCESS_TOKEN](../README.md#ACCESS_TOKEN), [NYLAS_API_KEY](../README.md#NYLAS_API_KEY)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | Events Response |  -  |
**400** | Bad Request |  -  |
**401** | Unauthorized |  -  |
**403** | Forbidden |  -  |
**429** | Rate limited. The provider or Nylas throttled the request. If a provider throttles a request and says how long to wait, the &#x60;Retry-After&#x60; header gives that number of seconds. When the header is missing, retry with exponential backoff. See [429 rate limit errors by provider](/docs/api/errors/400-response/#429-rate-limit-errors-by-provider). |  * Retry-After - The number of seconds to wait before retrying, rounded up. Present only when the provider, or Nylas for an Agent Account send, said how long to wait. <br>  |
**504** | Provider Failure |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **get_events_id**
> InlineObject54 get_events_id(calendar_id, grant_id, event_id, select=select, tentative_as_busy=tentative_as_busy)

**Synchronous variant:** `get_events_id_sync(...)` — same parameters and return type, but blocks until completion instead of requiring `await`.

Return an event

Returns the specified event.

Agent Account grants ignore the `select` query parameter and return the full Event object.

### Example

* Bearer (NYLAS_ACCESS_TOKEN) Authentication (ACCESS_TOKEN):
* Bearer (NYLAS_API_KEY) Authentication (NYLAS_API_KEY):

```python
import nylas_python_sdk
from nylas_python_sdk.models.inline_object54 import InlineObject54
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
    api_instance = nylas_python_sdk.EventsApi(api_client)
    calendar_id = 'calendar_id_example' # str | The calendar ID of the event.  For Microsoft, we do not validate whether the given calendar ID matches the real calendar ID of the event. This is due to a limitation of the Microsoft Graph API.  (Not supported for iCloud) You can use `primary` to query the user's primary calendar.  For an [Agent Account](/docs/v3/agent-accounts/calendars/#address-the-primary-calendar-in-calendar_id), you can also pass the account's own email address, in any letter case, to query its primary calendar. Any other email address returns a `400` error.
    grant_id = 'leyah@example.com' # str | ID of the grant to access. You can also use the email address associated with the grant, or use `/me/` to refer to the grant associated with an access token.
    event_id = 'event_id_example' # str | ID of the event to access. Nylas recommends you URL-encode this field, or you might receive a [`404` error](/docs/api/errors/400-response/) if the ID contains special characters (for example, `#`).
    select = 'select_example' # str | Specify fields that you want Nylas to return, as a comma-separated list (for example, `select=id,updated_at`). This allows you to receive only the portion of object data that you're interested in. You can use `select` to optimize response size and reduce latency by limiting queries to only the information that you need. (optional)
    tentative_as_busy = True # bool | (Microsoft and EWS only) When `true`, Nylas treats tentative events as busy. (optional) (default to True)

    try:
        # Return an event
        api_response = await api_instance.get_events_id(calendar_id, grant_id, event_id, select=select, tentative_as_busy=tentative_as_busy)
        print("The response of EventsApi->get_events_id:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling EventsApi->get_events_id: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **calendar_id** | **str**| The calendar ID of the event.  For Microsoft, we do not validate whether the given calendar ID matches the real calendar ID of the event. This is due to a limitation of the Microsoft Graph API.  (Not supported for iCloud) You can use &#x60;primary&#x60; to query the user&#39;s primary calendar.  For an [Agent Account](/docs/v3/agent-accounts/calendars/#address-the-primary-calendar-in-calendar_id), you can also pass the account&#39;s own email address, in any letter case, to query its primary calendar. Any other email address returns a &#x60;400&#x60; error. | 
 **grant_id** | **str**| ID of the grant to access. You can also use the email address associated with the grant, or use &#x60;/me/&#x60; to refer to the grant associated with an access token. | 
 **event_id** | **str**| ID of the event to access. Nylas recommends you URL-encode this field, or you might receive a [&#x60;404&#x60; error](/docs/api/errors/400-response/) if the ID contains special characters (for example, &#x60;#&#x60;). | 
 **select** | **str**| Specify fields that you want Nylas to return, as a comma-separated list (for example, &#x60;select&#x3D;id,updated_at&#x60;). This allows you to receive only the portion of object data that you&#39;re interested in. You can use &#x60;select&#x60; to optimize response size and reduce latency by limiting queries to only the information that you need. | [optional] 
 **tentative_as_busy** | **bool**| (Microsoft and EWS only) When &#x60;true&#x60;, Nylas treats tentative events as busy. | [optional] [default to True]

### Return type

[**InlineObject54**](InlineObject54.md)

### Authorization

[ACCESS_TOKEN](../README.md#ACCESS_TOKEN), [NYLAS_API_KEY](../README.md#NYLAS_API_KEY)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | Event Response |  -  |
**400** | Bad Request |  -  |
**401** | Unauthorized |  -  |
**403** | Forbidden |  -  |
**404** | Not Found |  -  |
**429** | Rate limited. The provider or Nylas throttled the request. If a provider throttles a request and says how long to wait, the &#x60;Retry-After&#x60; header gives that number of seconds. When the header is missing, retry with exponential backoff. See [429 rate limit errors by provider](/docs/api/errors/400-response/#429-rate-limit-errors-by-provider). |  * Retry-After - The number of seconds to wait before retrying, rounded up. Present only when the provider, or Nylas for an Agent Account send, said how long to wait. <br>  |
**504** | Provider Failure |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **import_events**
> InlineObject53 import_events(calendar_id, grant_id, limit=limit, page_token=page_token, start=start, end=end, select=select, recurrence_mode=recurrence_mode)

**Synchronous variant:** `import_events_sync(...)` — same parameters and return type, but blocks until completion instead of requiring `await`.

Import events

Returns a list of recurring events, recurring event exceptions, and single events from the
specified calendar within a given time frame. This is useful when you want to import, store, and
synchronize events from the time frame to your application (for example, to enrich events with
custom data or integrate events into your own calendaring solution).

By default, recurring-event results differ by provider:

- **Google:** Returns individual occurrences in the requested window, including edited and
  cancelled occurrences. Cancelled occurrences have `status=cancelled`. Series parents and
  their recurrence rules (`RRULE`) are not returned.
- **Microsoft:** Returns the series parent for ordinary occurrences and returns edits individually.
  A window containing only an edit can return the edit alone. A returned parent can start
  outside the window and includes the `RRULE` and `EXDATE` values for edits and deletions.
- **iCloud and EWS:** Retain their existing non-expanded listing behavior with series parents
  and provider-supplied overrides and exclusions.

Use [List Events](/docs/reference/api/events/get-all-events/) with `expand_recurring=false`
when you need series parents, recurrence rules, and edited occurrences instead of every
occurrence. The parameter remains supported and defaults to `true` on List Events. Import
Events does not accept `expand_recurring`. With Google's default Import behavior, use List
Events for non-expanded results or set `recurrence_mode=series` on Import Events. See [Choose List Events or Import Events](/docs/v3/calendar/recurring-events/#choose-list-events-or-import-events)
for a comparison.

Set `recurrence_mode=expanded` or
`recurrence_mode=series` to choose the same representation on Google, Microsoft Graph, iCloud, and EWS.
Omitting the parameter preserves the provider-specific behavior above. See
[Import recurrence modes](/docs/v3/calendar/recurring-events/#import-recurrence-modes) for
cancellation and pagination requirements.

### Limitations

- Nylas might return multiple instances of a single recurring event if the results are paginated.
- The number of events Nylas returns might be lower than `limit`, even if others match your
query parameters.
- Events are not guaranteed to be sorted by their start time.
- Nylas does not support [metadata](/docs/reference/api/#metadata) for this endpoint.
- Nylas does not support this endpoint for virtual calendars. Requests on a virtual calendar
grant return a `400` error.
- The `end` value must be later than `start`. If the two values are equal, Nylas returns a `400`
error.
- Agent Account grants ignore the `select` query parameter and return full Event objects.

### Example

* Bearer (NYLAS_ACCESS_TOKEN) Authentication (ACCESS_TOKEN):
* Bearer (NYLAS_API_KEY) Authentication (NYLAS_API_KEY):

```python
import nylas_python_sdk
from nylas_python_sdk.models.inline_object53 import InlineObject53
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
    api_instance = nylas_python_sdk.EventsApi(api_client)
    calendar_id = 'calendar_id_example' # str | Filter for the specified calendar ID.  (Not supported for iCloud) You can use `primary` to query the user's primary calendar.  For an [Agent Account](/docs/v3/agent-accounts/calendars/#address-the-primary-calendar-in-calendar_id), you can also pass the account's own email address, in any letter case, to query its primary calendar. Any other email address returns a `400` error.
    grant_id = 'grant_id_example' # str | ID of the grant to access. Use `/me/` to refer to the grant associated with an access token.
    limit = 50 # int | Specifies the maximum number of events Nylas returns in a single page of results. The actual number of events Nylas returns might be lower than this limit, even if other events match your query parameters. (optional) (default to 50)
    page_token = 'page_token_example' # str | An identifier that specifies which page of data to return. You can get this value from the `next_cursor` response field. See [Pagination](/docs/reference/api/#pagination) for more information. (optional)
    start = 56 # int | Filter for events that start at or after the specified time, in seconds using the Unix timestamp format. For example, if you filter for events that start at 9:00a.m., and the calendar includes an event that runs from 8:30–9:30a.m., Nylas returns that event.  Defaults to the time that you make the request.  The `start` value cannot be later than `end`. For iCloud accounts, the difference between `start` and `end` can't be greater than one year. (optional)
    end = 56 # int | Filter for events that end at or before the specified time, in seconds using the Unix timestamp format. For example, if you filter for events that end at 5:00p.m., and the calendar includes an event that runs from 4:30–5:30p.m., Nylas returns that event.  Defaults to one month from the time you make the request.  The `end` value cannot be earlier than `start`. For iCloud accounts, the difference between `start` and `end` can't be greater than one year. (optional)
    select = 'select_example' # str | Specify fields that you want Nylas to return, as a comma-separated list (for example, `select=id,updated_at`). This allows you to receive only the portion of object data that you're interested in. You can use `select` to optimize response size and reduce latency by limiting queries to only the information that you need. (optional)
    recurrence_mode = 'recurrence_mode_example' # str | Supported for Google, Microsoft Graph, iCloud, and Exchange (EWS). Choose a consistent Import Events recurrence representation across providers:  - `expanded`: Returns active individual occurrences and single events in the requested window,   including edited occurrences, without series parents or recurrence rules. Cancelled records   are excluded. Reconcile deletions only after fetching every page of the same window snapshot. - `series`: Returns series parents with recurrence rules and relevant overrides instead of   ordinary occurrences. Parents can start outside the requested window. Collect all pages and   merge exclusions using `master_event_id` and `original_start_time` before expanding a series.   Google series mode requires calendar permissions to read event details, not just free/busy.  Omit this parameter to preserve existing behavior: Google returns expanded results with its existing cancellation handling; Microsoft Graph, iCloud, and EWS retain their existing non-expanded series listing behavior. Import does not change the default for List Events or deprecate `expand_recurring=false`.  These modes return window snapshots, not deletion change feeds. Keep the same mode, calendar, window, limit, and field selection while paginating. A page token cannot be reused with another mode or with the parameter omitted. See [Import recurrence modes](/docs/v3/calendar/recurring-events/#import-recurrence-modes) for cancellation handling and snapshot reconciliation. (optional)

    try:
        # Import events
        api_response = await api_instance.import_events(calendar_id, grant_id, limit=limit, page_token=page_token, start=start, end=end, select=select, recurrence_mode=recurrence_mode)
        print("The response of EventsApi->import_events:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling EventsApi->import_events: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **calendar_id** | **str**| Filter for the specified calendar ID.  (Not supported for iCloud) You can use &#x60;primary&#x60; to query the user&#39;s primary calendar.  For an [Agent Account](/docs/v3/agent-accounts/calendars/#address-the-primary-calendar-in-calendar_id), you can also pass the account&#39;s own email address, in any letter case, to query its primary calendar. Any other email address returns a &#x60;400&#x60; error. | 
 **grant_id** | **str**| ID of the grant to access. Use &#x60;/me/&#x60; to refer to the grant associated with an access token. | 
 **limit** | **int**| Specifies the maximum number of events Nylas returns in a single page of results. The actual number of events Nylas returns might be lower than this limit, even if other events match your query parameters. | [optional] [default to 50]
 **page_token** | **str**| An identifier that specifies which page of data to return. You can get this value from the &#x60;next_cursor&#x60; response field. See [Pagination](/docs/reference/api/#pagination) for more information. | [optional] 
 **start** | **int**| Filter for events that start at or after the specified time, in seconds using the Unix timestamp format. For example, if you filter for events that start at 9:00a.m., and the calendar includes an event that runs from 8:30–9:30a.m., Nylas returns that event.  Defaults to the time that you make the request.  The &#x60;start&#x60; value cannot be later than &#x60;end&#x60;. For iCloud accounts, the difference between &#x60;start&#x60; and &#x60;end&#x60; can&#39;t be greater than one year. | [optional] 
 **end** | **int**| Filter for events that end at or before the specified time, in seconds using the Unix timestamp format. For example, if you filter for events that end at 5:00p.m., and the calendar includes an event that runs from 4:30–5:30p.m., Nylas returns that event.  Defaults to one month from the time you make the request.  The &#x60;end&#x60; value cannot be earlier than &#x60;start&#x60;. For iCloud accounts, the difference between &#x60;start&#x60; and &#x60;end&#x60; can&#39;t be greater than one year. | [optional] 
 **select** | **str**| Specify fields that you want Nylas to return, as a comma-separated list (for example, &#x60;select&#x3D;id,updated_at&#x60;). This allows you to receive only the portion of object data that you&#39;re interested in. You can use &#x60;select&#x60; to optimize response size and reduce latency by limiting queries to only the information that you need. | [optional] 
 **recurrence_mode** | **str**| Supported for Google, Microsoft Graph, iCloud, and Exchange (EWS). Choose a consistent Import Events recurrence representation across providers:  - &#x60;expanded&#x60;: Returns active individual occurrences and single events in the requested window,   including edited occurrences, without series parents or recurrence rules. Cancelled records   are excluded. Reconcile deletions only after fetching every page of the same window snapshot. - &#x60;series&#x60;: Returns series parents with recurrence rules and relevant overrides instead of   ordinary occurrences. Parents can start outside the requested window. Collect all pages and   merge exclusions using &#x60;master_event_id&#x60; and &#x60;original_start_time&#x60; before expanding a series.   Google series mode requires calendar permissions to read event details, not just free/busy.  Omit this parameter to preserve existing behavior: Google returns expanded results with its existing cancellation handling; Microsoft Graph, iCloud, and EWS retain their existing non-expanded series listing behavior. Import does not change the default for List Events or deprecate &#x60;expand_recurring&#x3D;false&#x60;.  These modes return window snapshots, not deletion change feeds. Keep the same mode, calendar, window, limit, and field selection while paginating. A page token cannot be reused with another mode or with the parameter omitted. See [Import recurrence modes](/docs/v3/calendar/recurring-events/#import-recurrence-modes) for cancellation handling and snapshot reconciliation. | [optional] 

### Return type

[**InlineObject53**](InlineObject53.md)

### Authorization

[ACCESS_TOKEN](../README.md#ACCESS_TOKEN), [NYLAS_API_KEY](../README.md#NYLAS_API_KEY)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | Events Response |  -  |
**400** | Bad Request |  -  |
**401** | Unauthorized |  -  |
**403** | Forbidden |  -  |
**429** | Rate limited. The provider or Nylas throttled the request. If a provider throttles a request and says how long to wait, the &#x60;Retry-After&#x60; header gives that number of seconds. When the header is missing, retry with exponential backoff. See [429 rate limit errors by provider](/docs/api/errors/400-response/#429-rate-limit-errors-by-provider). |  * Retry-After - The number of seconds to wait before retrying, rounded up. Present only when the provider, or Nylas for an Agent Account send, said how long to wait. <br>  |
**504** | Provider Failure |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **put_events_id**
> InlineObject54 put_events_id(calendar_id, grant_id, event_id, select=select, notify_participants=notify_participants, tentative_as_busy=tentative_as_busy, event_update=event_update)

**Synchronous variant:** `put_events_id_sync(...)` — same parameters and return type, but blocks until completion instead of requiring `await`.

Update an event

Updates the specified event, conference, or metadata.

When you make a `PUT` request, Nylas replaces all data in the nested object with the information
included in your request. For more information, see
[Updating objects](/docs/reference/api/#updating-objects).

### Limitations

Nylas handles updating and deleting events similarly to other endpoints, with the following
restrictions:

- You can't update events where `read_only` is `true`.
- You can't update events where the parent calendar's `read_only` field is `true`.

### Example

* Bearer (NYLAS_ACCESS_TOKEN) Authentication (ACCESS_TOKEN):
* Bearer (NYLAS_API_KEY) Authentication (NYLAS_API_KEY):

```python
import nylas_python_sdk
from nylas_python_sdk.models.event_update import EventUpdate
from nylas_python_sdk.models.inline_object54 import InlineObject54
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
    api_instance = nylas_python_sdk.EventsApi(api_client)
    calendar_id = 'calendar_id_example' # str | The calendar ID of the event.  For Microsoft, we do not validate whether the given calendar ID matches the real calendar ID of the event. This is due to a limitation of the Microsoft Graph API.  (Not supported for iCloud) You can use `primary` to query the user's primary calendar.  For an [Agent Account](/docs/v3/agent-accounts/calendars/#address-the-primary-calendar-in-calendar_id), you can also pass the account's own email address, in any letter case, to query its primary calendar. Any other email address returns a `400` error.
    grant_id = 'leyah@example.com' # str | ID of the grant to access. You can also use the email address associated with the grant, or use `/me/` to refer to the grant associated with an access token.
    event_id = 'event_id_example' # str | ID of the event to access. Nylas recommends you URL-encode this field, or you might receive a [`404` error](/docs/api/errors/400-response/) if the ID contains special characters (for example, `#`).
    select = 'select_example' # str | Specify fields that you want Nylas to return, as a comma-separated list (for example, `select=id,updated_at`). This allows you to receive only the portion of object data that you're interested in. You can use `select` to optimize response size and reduce latency by limiting queries to only the information that you need. (optional)
    notify_participants = True # bool | When `true`, the provider emails participants about the change. Set to `false` to make the change without notifying participants.  Microsoft returns a `400` error for `notify_participants=false`. iCloud ignores the setting and always notifies participants. (optional) (default to True)
    tentative_as_busy = True # bool | (Microsoft and EWS only) When `true`, Nylas treats tentative events as busy. (optional) (default to True)
    event_update = {title=Birthday Party, busy=true, participants=[{name=Aristotle, email=aristotle@example.com}], description=Come ready to skate, when={time=1633698000, timezone=America/New_York}, location=Roller Rink, recurrence=[RRULE:FREQ=WEEKLY;BYDAY=MO, EXDATE:20211011T000000Z], reminders={use_default=false, overrides=[{reminder_minutes=10, reminder_method=email}]}, notetaker={notetaker_settings={name=Nylas Notetaker, recording_type=audio_video, transcription=true, transcription_settings={expected_languages=[en, es], fallback_language=en}, summary=true, action_items=true, leave_after_silence_seconds=360}}} # EventUpdate |  (optional)

    try:
        # Update an event
        api_response = await api_instance.put_events_id(calendar_id, grant_id, event_id, select=select, notify_participants=notify_participants, tentative_as_busy=tentative_as_busy, event_update=event_update)
        print("The response of EventsApi->put_events_id:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling EventsApi->put_events_id: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **calendar_id** | **str**| The calendar ID of the event.  For Microsoft, we do not validate whether the given calendar ID matches the real calendar ID of the event. This is due to a limitation of the Microsoft Graph API.  (Not supported for iCloud) You can use &#x60;primary&#x60; to query the user&#39;s primary calendar.  For an [Agent Account](/docs/v3/agent-accounts/calendars/#address-the-primary-calendar-in-calendar_id), you can also pass the account&#39;s own email address, in any letter case, to query its primary calendar. Any other email address returns a &#x60;400&#x60; error. | 
 **grant_id** | **str**| ID of the grant to access. You can also use the email address associated with the grant, or use &#x60;/me/&#x60; to refer to the grant associated with an access token. | 
 **event_id** | **str**| ID of the event to access. Nylas recommends you URL-encode this field, or you might receive a [&#x60;404&#x60; error](/docs/api/errors/400-response/) if the ID contains special characters (for example, &#x60;#&#x60;). | 
 **select** | **str**| Specify fields that you want Nylas to return, as a comma-separated list (for example, &#x60;select&#x3D;id,updated_at&#x60;). This allows you to receive only the portion of object data that you&#39;re interested in. You can use &#x60;select&#x60; to optimize response size and reduce latency by limiting queries to only the information that you need. | [optional] 
 **notify_participants** | **bool**| When &#x60;true&#x60;, the provider emails participants about the change. Set to &#x60;false&#x60; to make the change without notifying participants.  Microsoft returns a &#x60;400&#x60; error for &#x60;notify_participants&#x3D;false&#x60;. iCloud ignores the setting and always notifies participants. | [optional] [default to True]
 **tentative_as_busy** | **bool**| (Microsoft and EWS only) When &#x60;true&#x60;, Nylas treats tentative events as busy. | [optional] [default to True]
 **event_update** | [**EventUpdate**](EventUpdate.md)|  | [optional] 

### Return type

[**InlineObject54**](InlineObject54.md)

### Authorization

[ACCESS_TOKEN](../README.md#ACCESS_TOKEN), [NYLAS_API_KEY](../README.md#NYLAS_API_KEY)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | Event Response |  -  |
**400** | Bad Request |  -  |
**401** | Unauthorized |  -  |
**403** | Forbidden |  -  |
**404** | Not Found |  -  |
**429** | Rate limited. The provider or Nylas throttled the request. If a provider throttles a request and says how long to wait, the &#x60;Retry-After&#x60; header gives that number of seconds. When the header is missing, retry with exponential backoff. See [429 rate limit errors by provider](/docs/api/errors/400-response/#429-rate-limit-errors-by-provider). |  * Retry-After - The number of seconds to wait before retrying, rounded up. Present only when the provider, or Nylas for an Agent Account send, said how long to wait. <br>  |
**504** | Provider Failure |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **send_rsvp**
> InlineObject56 send_rsvp(calendar_id, grant_id, event_id, skip_nylas_email=skip_nylas_email, event_send_rsvp=event_send_rsvp)

**Synchronous variant:** `send_rsvp_sync(...)` — same parameters and return type, but blocks until completion instead of requiring `await`.

Send RSVP

(Supported for Google, Microsoft, EWS, and Agent Account grants only) Sends a response to an event
that you're added to as a participant. You can't directly update events as a participant.

For most events on EWS, if you decline the event by sending a "no" RSVP response, it's removed from
your calendar. If an EWS administrator disabled the option to remove declined events from calendars,
the event remains on the calendar with the "no" RSVP status.

Due to a provider limitation, Microsoft Graph might not update the event status properly.

Google allows the meeting organizer to reply "yes", "maybe", and "no" to event invitations. However,
other providers do not allow meeting organizers to reply to their own event.

Nylas sends calendar RSVPs to the event organizer as email updates.
This can duplicate the RSVP email sent by the calendar provider.
If you want to stop Nylas from sending the RSVP email, 
you can set the `skip_nylas_email` field to `true` in the query parameters.

If your application does not implement the
[scopes that allow you to send messages](/docs/dev-guide/scopes/#email-api-scopes), Nylas updates
the RSVP for the event and returns a `200` with an error message. Event participants on the same provider
will see the update, but participants on other providers will not.

### Example

* Bearer (NYLAS_ACCESS_TOKEN) Authentication (ACCESS_TOKEN):
* Bearer (NYLAS_API_KEY) Authentication (NYLAS_API_KEY):

```python
import nylas_python_sdk
from nylas_python_sdk.models.event_send_rsvp import EventSendRsvp
from nylas_python_sdk.models.inline_object56 import InlineObject56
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
    api_instance = nylas_python_sdk.EventsApi(api_client)
    calendar_id = 'calendar_id_example' # str | Filter for the specified calendar ID.  (Not supported for iCloud) You can use `primary` to query the user's primary calendar.  For an [Agent Account](/docs/v3/agent-accounts/calendars/#address-the-primary-calendar-in-calendar_id), you can also pass the account's own email address, in any letter case, to query its primary calendar. Any other email address returns a `400` error.
    grant_id = 'grant_id_example' # str | ID of the grant to access. Use `/me/` to refer to the grant associated with an access token.
    event_id = 'event_id_example' # str | ID of the event to access. Nylas recommends you URL-encode this field, or you might receive a [`404` error](/docs/api/errors/400-response/) if the ID contains special characters (for example, `#`).
    skip_nylas_email = False # bool | When `true`, Nylas does not send the RSVP email to the event organizer. (optional) (default to False)
    event_send_rsvp = nylas_python_sdk.EventSendRsvp() # EventSendRsvp |  (optional)

    try:
        # Send RSVP
        api_response = await api_instance.send_rsvp(calendar_id, grant_id, event_id, skip_nylas_email=skip_nylas_email, event_send_rsvp=event_send_rsvp)
        print("The response of EventsApi->send_rsvp:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling EventsApi->send_rsvp: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **calendar_id** | **str**| Filter for the specified calendar ID.  (Not supported for iCloud) You can use &#x60;primary&#x60; to query the user&#39;s primary calendar.  For an [Agent Account](/docs/v3/agent-accounts/calendars/#address-the-primary-calendar-in-calendar_id), you can also pass the account&#39;s own email address, in any letter case, to query its primary calendar. Any other email address returns a &#x60;400&#x60; error. | 
 **grant_id** | **str**| ID of the grant to access. Use &#x60;/me/&#x60; to refer to the grant associated with an access token. | 
 **event_id** | **str**| ID of the event to access. Nylas recommends you URL-encode this field, or you might receive a [&#x60;404&#x60; error](/docs/api/errors/400-response/) if the ID contains special characters (for example, &#x60;#&#x60;). | 
 **skip_nylas_email** | **bool**| When &#x60;true&#x60;, Nylas does not send the RSVP email to the event organizer. | [optional] [default to False]
 **event_send_rsvp** | [**EventSendRsvp**](EventSendRsvp.md)|  | [optional] 

### Return type

[**InlineObject56**](InlineObject56.md)

### Authorization

[ACCESS_TOKEN](../README.md#ACCESS_TOKEN), [NYLAS_API_KEY](../README.md#NYLAS_API_KEY)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | Send-RSVP Response |  -  |
**400** | Bad Request |  -  |
**401** | Unauthorized |  -  |
**403** | Forbidden |  -  |
**404** | Not Found |  -  |
**429** | Rate limited. The provider or Nylas throttled the request. If a provider throttles a request and says how long to wait, the &#x60;Retry-After&#x60; header gives that number of seconds. When the header is missing, retry with exponential backoff. See [429 rate limit errors by provider](/docs/api/errors/400-response/#429-rate-limit-errors-by-provider). |  * Retry-After - The number of seconds to wait before retrying, rounded up. Present only when the provider, or Nylas for an Agent Account send, said how long to wait. <br>  |
**504** | Provider Failure |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

