# nylas_python_sdk.CalendarApi

All URIs are relative to *https://api.us.nylas.com*

Method | HTTP request | Description
------------- | ------------- | -------------
[**create_calendar**](CalendarApi.md#create_calendar) | **POST** /v3/grants/{grant_id}/calendars | Create a calendar
[**delete_calendars_id**](CalendarApi.md#delete_calendars_id) | **DELETE** /v3/grants/{grant_id}/calendars/{calendar_id} | Delete a calendar
[**get_all_calendars**](CalendarApi.md#get_all_calendars) | **GET** /v3/grants/{grant_id}/calendars | Return all calendars
[**get_calendars_id**](CalendarApi.md#get_calendars_id) | **GET** /v3/grants/{grant_id}/calendars/{calendar_id} | Return a calendar
[**post_availability**](CalendarApi.md#post_availability) | **POST** /v3/calendars/availability | Get availability
[**post_calendars_free_busy**](CalendarApi.md#post_calendars_free_busy) | **POST** /v3/grants/{grant_id}/calendars/free-busy | Get free/busy schedule
[**put_calendars_id**](CalendarApi.md#put_calendars_id) | **PUT** /v3/grants/{grant_id}/calendars/{calendar_id} | Update a calendar


# **create_calendar**
> InlineObject50 create_calendar(grant_id, select=select, create_calendar_request=create_calendar_request)

**Synchronous variant:** `create_calendar_sync(...)` — same parameters and return type, but blocks until completion instead of requiring `await`.

Create a calendar

Creates a calendar.

Agent Account grants return `201 Created`. All other grants return `200 OK`.

### Agent Account limitations

- Agent Account calendars don't store `metadata`. Nylas accepts the field and omits it from
the response.
- Agent Account grants ignore the `select` query parameter and return the full Calendar object.

### Example

* Bearer (NYLAS_ACCESS_TOKEN) Authentication (ACCESS_TOKEN):
* Bearer (NYLAS_API_KEY) Authentication (NYLAS_API_KEY):

```python
import nylas_python_sdk
from nylas_python_sdk.models.create_calendar_request import CreateCalendarRequest
from nylas_python_sdk.models.inline_object50 import InlineObject50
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
    api_instance = nylas_python_sdk.CalendarApi(api_client)
    grant_id = 'nyla@example.com' # str | ID of the grant to access. You can also use the email address associated with the grant, or use `/me/` to refer to the grant associated with an access token.
    select = 'select_example' # str | Specify fields that you want Nylas to return, as a comma-separated list (for example, `select=id,updated_at`). This allows you to receive only the portion of object data that you're interested in. You can use `select` to optimize response size and reduce latency by limiting queries to only the information that you need. (optional)
    create_calendar_request = {description=Calendar for work events., location=Los Angeles, name=Work Calendar, notetaker={notetaker_settings={name=Nyla's Notetaker, action_items=true, action_items_settings={custom_instructions=Only return the 5 most important action items.}, recording_type=audio_video, summary=true, summary_settings={custom_instructions=Return this summary in the MEDPIC sales methodology.}, transcription=true, transcription_settings={expected_languages=[en, es], fallback_language=en}}, rules={event_selection=[internal, [own_events, external]], participant_filter={participants_gte=5, participants_lte=10}}}, timezone=America/Los_Angeles} # CreateCalendarRequest |  (optional)

    try:
        # Create a calendar
        api_response = await api_instance.create_calendar(grant_id, select=select, create_calendar_request=create_calendar_request)
        print("The response of CalendarApi->create_calendar:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling CalendarApi->create_calendar: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **grant_id** | **str**| ID of the grant to access. You can also use the email address associated with the grant, or use &#x60;/me/&#x60; to refer to the grant associated with an access token. | 
 **select** | **str**| Specify fields that you want Nylas to return, as a comma-separated list (for example, &#x60;select&#x3D;id,updated_at&#x60;). This allows you to receive only the portion of object data that you&#39;re interested in. You can use &#x60;select&#x60; to optimize response size and reduce latency by limiting queries to only the information that you need. | [optional] 
 **create_calendar_request** | [**CreateCalendarRequest**](CreateCalendarRequest.md)|  | [optional] 

### Return type

[**InlineObject50**](InlineObject50.md)

### Authorization

[ACCESS_TOKEN](../README.md#ACCESS_TOKEN), [NYLAS_API_KEY](../README.md#NYLAS_API_KEY)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | Calendar Response |  -  |
**201** | Calendar Response |  -  |
**400** | Bad Request |  -  |
**401** | Unauthorized |  -  |
**403** | Forbidden |  -  |
**404** | Not Found |  -  |
**429** | Rate limited. The provider or Nylas throttled the request. If a provider throttles a request and says how long to wait, the &#x60;Retry-After&#x60; header gives that number of seconds. When the header is missing, retry with exponential backoff. See [429 rate limit errors by provider](/docs/api/errors/400-response/#429-rate-limit-errors-by-provider). |  * Retry-After - The number of seconds to wait before retrying, rounded up. Present only when the provider, or Nylas for an Agent Account send, said how long to wait. <br>  |
**504** | Provider Failure |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **delete_calendars_id**
> DeleteBookingsId200Response delete_calendars_id(grant_id, calendar_id)

**Synchronous variant:** `delete_calendars_id_sync(...)` — same parameters and return type, but blocks until completion instead of requiring `await`.

Delete a calendar

Deletes the specified calendar. You _cannot_ delete the primary calendar associated with an
account (`"is_primary": true`).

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
    api_instance = nylas_python_sdk.CalendarApi(api_client)
    grant_id = 'grant_id_example' # str | ID of the grant to access. Use `/me/` to refer to the grant associated with an access token.
    calendar_id = 'calendar_id_example' # str | ID of the calendar to access. You can use `primary` to refer to the primary calendar associated with a grant. Nylas recommends you URL-encode this field, or you might receive a [`404` error](/docs/api/errors/400-response/) if the ID contains special characters (for example, `#`).  For an [Agent Account](/docs/v3/agent-accounts/calendars/#address-the-primary-calendar-in-calendar_id), the `GET` and `PUT` requests also accept the account's own email address, in any letter case, to reach its primary calendar. `DELETE` takes the calendar's real ID only.

    try:
        # Delete a calendar
        api_response = await api_instance.delete_calendars_id(grant_id, calendar_id)
        print("The response of CalendarApi->delete_calendars_id:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling CalendarApi->delete_calendars_id: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **grant_id** | **str**| ID of the grant to access. Use &#x60;/me/&#x60; to refer to the grant associated with an access token. | 
 **calendar_id** | **str**| ID of the calendar to access. You can use &#x60;primary&#x60; to refer to the primary calendar associated with a grant. Nylas recommends you URL-encode this field, or you might receive a [&#x60;404&#x60; error](/docs/api/errors/400-response/) if the ID contains special characters (for example, &#x60;#&#x60;).  For an [Agent Account](/docs/v3/agent-accounts/calendars/#address-the-primary-calendar-in-calendar_id), the &#x60;GET&#x60; and &#x60;PUT&#x60; requests also accept the account&#39;s own email address, in any letter case, to reach its primary calendar. &#x60;DELETE&#x60; takes the calendar&#39;s real ID only. | 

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

# **get_all_calendars**
> InlineObject49 get_all_calendars(grant_id, select=select, limit=limit, metadata_pair=metadata_pair, page_token=page_token)

**Synchronous variant:** `get_all_calendars_sync(...)` — same parameters and return type, but blocks until completion instead of requiring `await`.

Return all calendars

(Not supported for IMAP) Returns all calendars.

### Agent Account limitations

- Agent Account grants ignore the `select` and `metadata_pair` query parameters. Nylas returns
every calendar on the grant with all of its fields.
- For Agent Account grants, `limit` defaults to `10`.

### Example

* Bearer (NYLAS_ACCESS_TOKEN) Authentication (ACCESS_TOKEN):
* Bearer (NYLAS_API_KEY) Authentication (NYLAS_API_KEY):

```python
import nylas_python_sdk
from nylas_python_sdk.models.inline_object49 import InlineObject49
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
    api_instance = nylas_python_sdk.CalendarApi(api_client)
    grant_id = 'nyla@example.com' # str | ID of the grant to access. You can also use the email address associated with the grant, or use `/me/` to refer to the grant associated with an access token.
    select = 'select_example' # str | Specify fields that you want Nylas to return, as a comma-separated list (for example, `select=id,updated_at`). This allows you to receive only the portion of object data that you're interested in. You can use `select` to optimize response size and reduce latency by limiting queries to only the information that you need. (optional)
    limit = 50 # int | The maximum number of objects to return. See [Pagination](/docs/reference/api/#pagination) for more information. (optional) (default to 50)
    metadata_pair = 'metadata_pair_example' # str | Pass one indexed metadata key/value pair (for example, `?metadata_pair=key1:value`) to search for objects. The key must be `key1`, `key2`, `key3`, `key4`, or `key5`. See [Metadata](/docs/reference/api/#metadata) for more information. (optional)
    page_token = 'page_token_example' # str | An identifier that specifies which page of data to return. You can get this value from the `next_cursor` response field. See [Pagination](/docs/reference/api/#pagination) for more information. (optional)

    try:
        # Return all calendars
        api_response = await api_instance.get_all_calendars(grant_id, select=select, limit=limit, metadata_pair=metadata_pair, page_token=page_token)
        print("The response of CalendarApi->get_all_calendars:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling CalendarApi->get_all_calendars: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **grant_id** | **str**| ID of the grant to access. You can also use the email address associated with the grant, or use &#x60;/me/&#x60; to refer to the grant associated with an access token. | 
 **select** | **str**| Specify fields that you want Nylas to return, as a comma-separated list (for example, &#x60;select&#x3D;id,updated_at&#x60;). This allows you to receive only the portion of object data that you&#39;re interested in. You can use &#x60;select&#x60; to optimize response size and reduce latency by limiting queries to only the information that you need. | [optional] 
 **limit** | **int**| The maximum number of objects to return. See [Pagination](/docs/reference/api/#pagination) for more information. | [optional] [default to 50]
 **metadata_pair** | **str**| Pass one indexed metadata key/value pair (for example, &#x60;?metadata_pair&#x3D;key1:value&#x60;) to search for objects. The key must be &#x60;key1&#x60;, &#x60;key2&#x60;, &#x60;key3&#x60;, &#x60;key4&#x60;, or &#x60;key5&#x60;. See [Metadata](/docs/reference/api/#metadata) for more information. | [optional] 
 **page_token** | **str**| An identifier that specifies which page of data to return. You can get this value from the &#x60;next_cursor&#x60; response field. See [Pagination](/docs/reference/api/#pagination) for more information. | [optional] 

### Return type

[**InlineObject49**](InlineObject49.md)

### Authorization

[ACCESS_TOKEN](../README.md#ACCESS_TOKEN), [NYLAS_API_KEY](../README.md#NYLAS_API_KEY)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | Calendars Response |  -  |
**400** | Bad Request |  -  |
**401** | Unauthorized |  -  |
**403** | Forbidden |  -  |
**404** | Not Found |  -  |
**429** | Rate limited. The provider or Nylas throttled the request. If a provider throttles a request and says how long to wait, the &#x60;Retry-After&#x60; header gives that number of seconds. When the header is missing, retry with exponential backoff. See [429 rate limit errors by provider](/docs/api/errors/400-response/#429-rate-limit-errors-by-provider). |  * Retry-After - The number of seconds to wait before retrying, rounded up. Present only when the provider, or Nylas for an Agent Account send, said how long to wait. <br>  |
**504** | Provider Failure |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **get_calendars_id**
> InlineObject50 get_calendars_id(grant_id, calendar_id, select=select)

**Synchronous variant:** `get_calendars_id_sync(...)` — same parameters and return type, but blocks until completion instead of requiring `await`.

Return a calendar

Returns the specified calendar.

Agent Account grants ignore the `select` query parameter and return the full Calendar object.

### Example

* Bearer (NYLAS_ACCESS_TOKEN) Authentication (ACCESS_TOKEN):
* Bearer (NYLAS_API_KEY) Authentication (NYLAS_API_KEY):

```python
import nylas_python_sdk
from nylas_python_sdk.models.inline_object50 import InlineObject50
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
    api_instance = nylas_python_sdk.CalendarApi(api_client)
    grant_id = 'grant_id_example' # str | ID of the grant to access. Use `/me/` to refer to the grant associated with an access token.
    calendar_id = 'calendar_id_example' # str | ID of the calendar to access. You can use `primary` to refer to the primary calendar associated with a grant. Nylas recommends you URL-encode this field, or you might receive a [`404` error](/docs/api/errors/400-response/) if the ID contains special characters (for example, `#`).  For an [Agent Account](/docs/v3/agent-accounts/calendars/#address-the-primary-calendar-in-calendar_id), the `GET` and `PUT` requests also accept the account's own email address, in any letter case, to reach its primary calendar. `DELETE` takes the calendar's real ID only.
    select = 'select_example' # str | Specify fields that you want Nylas to return, as a comma-separated list (for example, `select=id,updated_at`). This allows you to receive only the portion of object data that you're interested in. You can use `select` to optimize response size and reduce latency by limiting queries to only the information that you need. (optional)

    try:
        # Return a calendar
        api_response = await api_instance.get_calendars_id(grant_id, calendar_id, select=select)
        print("The response of CalendarApi->get_calendars_id:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling CalendarApi->get_calendars_id: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **grant_id** | **str**| ID of the grant to access. Use &#x60;/me/&#x60; to refer to the grant associated with an access token. | 
 **calendar_id** | **str**| ID of the calendar to access. You can use &#x60;primary&#x60; to refer to the primary calendar associated with a grant. Nylas recommends you URL-encode this field, or you might receive a [&#x60;404&#x60; error](/docs/api/errors/400-response/) if the ID contains special characters (for example, &#x60;#&#x60;).  For an [Agent Account](/docs/v3/agent-accounts/calendars/#address-the-primary-calendar-in-calendar_id), the &#x60;GET&#x60; and &#x60;PUT&#x60; requests also accept the account&#39;s own email address, in any letter case, to reach its primary calendar. &#x60;DELETE&#x60; takes the calendar&#39;s real ID only. | 
 **select** | **str**| Specify fields that you want Nylas to return, as a comma-separated list (for example, &#x60;select&#x3D;id,updated_at&#x60;). This allows you to receive only the portion of object data that you&#39;re interested in. You can use &#x60;select&#x60; to optimize response size and reduce latency by limiting queries to only the information that you need. | [optional] 

### Return type

[**InlineObject50**](InlineObject50.md)

### Authorization

[ACCESS_TOKEN](../README.md#ACCESS_TOKEN), [NYLAS_API_KEY](../README.md#NYLAS_API_KEY)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | Calendar Response |  -  |
**400** | Bad Request |  -  |
**401** | Unauthorized |  -  |
**403** | Forbidden |  -  |
**404** | Not Found |  -  |
**429** | Rate limited. The provider or Nylas throttled the request. If a provider throttles a request and says how long to wait, the &#x60;Retry-After&#x60; header gives that number of seconds. When the header is missing, retry with exponential backoff. See [429 rate limit errors by provider](/docs/api/errors/400-response/#429-rate-limit-errors-by-provider). |  * Retry-After - The number of seconds to wait before retrying, rounded up. Present only when the provider, or Nylas for an Agent Account send, said how long to wait. <br>  |
**504** | Provider Failure |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **post_availability**
> InlineObject51 post_availability(post_availability_request=post_availability_request)

**Synchronous variant:** `post_availability_sync(...)` — same parameters and return type, but blocks until completion instead of requiring `await`.

Get availability

Returns availability information for the specified user or group of users. All participants' email
addresses must be associated with valid Nylas grants, and should be unique within their application.

### Example

* Bearer (NYLAS_API_KEY) Authentication (NYLAS_API_KEY):

```python
import nylas_python_sdk
from nylas_python_sdk.models.inline_object51 import InlineObject51
from nylas_python_sdk.models.post_availability_request import PostAvailabilityRequest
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
    api_instance = nylas_python_sdk.CalendarApi(api_client)
    post_availability_request = nylas_python_sdk.PostAvailabilityRequest() # PostAvailabilityRequest |  (optional)

    try:
        # Get availability
        api_response = await api_instance.post_availability(post_availability_request=post_availability_request)
        print("The response of CalendarApi->post_availability:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling CalendarApi->post_availability: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **post_availability_request** | [**PostAvailabilityRequest**](PostAvailabilityRequest.md)|  | [optional] 

### Return type

[**InlineObject51**](InlineObject51.md)

### Authorization

[NYLAS_API_KEY](../README.md#NYLAS_API_KEY)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | Return availability |  -  |
**400** | Bad Request |  -  |
**401** | Unauthorized |  -  |
**403** | Forbidden |  -  |
**429** | Rate limited. The provider or Nylas throttled the request. If a provider throttles a request and says how long to wait, the &#x60;Retry-After&#x60; header gives that number of seconds. When the header is missing, retry with exponential backoff. See [429 rate limit errors by provider](/docs/api/errors/400-response/#429-rate-limit-errors-by-provider). |  * Retry-After - The number of seconds to wait before retrying, rounded up. Present only when the provider, or Nylas for an Agent Account send, said how long to wait. <br>  |
**504** | Provider Failure |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **post_calendars_free_busy**
> InlineObject52 post_calendars_free_busy(grant_id, freebusy_request=freebusy_request)

**Synchronous variant:** `post_calendars_free_busy_sync(...)` — same parameters and return type, but blocks until completion instead of requiring `await`.

Get free/busy schedule

(Not supported for iCloud) Returns the free/busy schedule for the specified
list of email addresses.

### Keep in mind

- The grant ID included in the request _must_ have access to view the provided email addresses'
free/busy data. This is usually configured by the provider.
- All specified email addresses must use the same provider.
- This endpoint always returns `200 OK`, even if one of the responses returns an error. Be sure
to check for any errors in the list of responses.
- Microsoft's availability calculation is limited to a maximum of 1,000 entries per time slot for
each email address included in the request.
- The free/busy response does not include all-day room resource bookings on Google or Microsoft.
- You can include up to 20 email addresses for Microsoft Graph, and up to 50 email addresses for Google in a single request.

### Example

* Bearer (NYLAS_ACCESS_TOKEN) Authentication (ACCESS_TOKEN):
* Bearer (NYLAS_API_KEY) Authentication (NYLAS_API_KEY):

```python
import nylas_python_sdk
from nylas_python_sdk.models.freebusy_request import FreebusyRequest
from nylas_python_sdk.models.inline_object52 import InlineObject52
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
    api_instance = nylas_python_sdk.CalendarApi(api_client)
    grant_id = 'grant_id_example' # str | ID of the grant to access. Use `/me/` to refer to the grant associated with an access token.
    freebusy_request = {start_time=1633698000, end_time=1633698000, emails=[user1@example.com, user2@example.com]} # FreebusyRequest |  (optional)

    try:
        # Get free/busy schedule
        api_response = await api_instance.post_calendars_free_busy(grant_id, freebusy_request=freebusy_request)
        print("The response of CalendarApi->post_calendars_free_busy:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling CalendarApi->post_calendars_free_busy: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **grant_id** | **str**| ID of the grant to access. Use &#x60;/me/&#x60; to refer to the grant associated with an access token. | 
 **freebusy_request** | [**FreebusyRequest**](FreebusyRequest.md)|  | [optional] 

### Return type

[**InlineObject52**](InlineObject52.md)

### Authorization

[ACCESS_TOKEN](../README.md#ACCESS_TOKEN), [NYLAS_API_KEY](../README.md#NYLAS_API_KEY)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | Free/Busy Response |  -  |
**400** | Bad Request |  -  |
**401** | Unauthorized |  -  |
**403** | Forbidden |  -  |
**404** | Not Found |  -  |
**429** | Rate limited. The provider or Nylas throttled the request. If a provider throttles a request and says how long to wait, the &#x60;Retry-After&#x60; header gives that number of seconds. When the header is missing, retry with exponential backoff. See [429 rate limit errors by provider](/docs/api/errors/400-response/#429-rate-limit-errors-by-provider). |  * Retry-After - The number of seconds to wait before retrying, rounded up. Present only when the provider, or Nylas for an Agent Account send, said how long to wait. <br>  |
**504** | Provider Failure |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **put_calendars_id**
> InlineObject50 put_calendars_id(grant_id, calendar_id, select=select, put_calendars_id_request=put_calendars_id_request)

**Synchronous variant:** `put_calendars_id_sync(...)` — same parameters and return type, but blocks until completion instead of requiring `await`.

Update a calendar

Updates the specified calendar.

When you make a `PUT` request, Nylas replaces all data in the nested object with the information
included in your request. For more information, see
[Updating objects](/docs/reference/api/#updating-objects).

### Agent Account limitations

- Agent Account calendars don't store `metadata`. Nylas accepts the field and omits it from
the response.
- Agent Account grants ignore the `select` query parameter and return the full Calendar object.

### Example

* Bearer (NYLAS_ACCESS_TOKEN) Authentication (ACCESS_TOKEN):
* Bearer (NYLAS_API_KEY) Authentication (NYLAS_API_KEY):

```python
import nylas_python_sdk
from nylas_python_sdk.models.inline_object50 import InlineObject50
from nylas_python_sdk.models.put_calendars_id_request import PutCalendarsIdRequest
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
    api_instance = nylas_python_sdk.CalendarApi(api_client)
    grant_id = 'grant_id_example' # str | ID of the grant to access. Use `/me/` to refer to the grant associated with an access token.
    calendar_id = 'calendar_id_example' # str | ID of the calendar to access. You can use `primary` to refer to the primary calendar associated with a grant. Nylas recommends you URL-encode this field, or you might receive a [`404` error](/docs/api/errors/400-response/) if the ID contains special characters (for example, `#`).  For an [Agent Account](/docs/v3/agent-accounts/calendars/#address-the-primary-calendar-in-calendar_id), the `GET` and `PUT` requests also accept the account's own email address, in any letter case, to reach its primary calendar. `DELETE` takes the calendar's real ID only.
    select = 'select_example' # str | Specify fields that you want Nylas to return, as a comma-separated list (for example, `select=id,updated_at`). This allows you to receive only the portion of object data that you're interested in. You can use `select` to optimize response size and reduce latency by limiting queries to only the information that you need. (optional)
    put_calendars_id_request = {name=My New Calendar, description=Description of my new calendar, location=Location description, timezone=America/Los_Angeles, hex_color=#039BE5, notetaker={notetaker_settings={name=Nylas Notetaker, recording_type=audio_video, transcription=true, transcription_settings={expected_languages=[en, es], fallback_language=en}}, rules={event_selection=[internal]}}} # PutCalendarsIdRequest |  (optional)

    try:
        # Update a calendar
        api_response = await api_instance.put_calendars_id(grant_id, calendar_id, select=select, put_calendars_id_request=put_calendars_id_request)
        print("The response of CalendarApi->put_calendars_id:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling CalendarApi->put_calendars_id: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **grant_id** | **str**| ID of the grant to access. Use &#x60;/me/&#x60; to refer to the grant associated with an access token. | 
 **calendar_id** | **str**| ID of the calendar to access. You can use &#x60;primary&#x60; to refer to the primary calendar associated with a grant. Nylas recommends you URL-encode this field, or you might receive a [&#x60;404&#x60; error](/docs/api/errors/400-response/) if the ID contains special characters (for example, &#x60;#&#x60;).  For an [Agent Account](/docs/v3/agent-accounts/calendars/#address-the-primary-calendar-in-calendar_id), the &#x60;GET&#x60; and &#x60;PUT&#x60; requests also accept the account&#39;s own email address, in any letter case, to reach its primary calendar. &#x60;DELETE&#x60; takes the calendar&#39;s real ID only. | 
 **select** | **str**| Specify fields that you want Nylas to return, as a comma-separated list (for example, &#x60;select&#x3D;id,updated_at&#x60;). This allows you to receive only the portion of object data that you&#39;re interested in. You can use &#x60;select&#x60; to optimize response size and reduce latency by limiting queries to only the information that you need. | [optional] 
 **put_calendars_id_request** | [**PutCalendarsIdRequest**](PutCalendarsIdRequest.md)|  | [optional] 

### Return type

[**InlineObject50**](InlineObject50.md)

### Authorization

[ACCESS_TOKEN](../README.md#ACCESS_TOKEN), [NYLAS_API_KEY](../README.md#NYLAS_API_KEY)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | Calendar Response |  -  |
**400** | Bad Request |  -  |
**401** | Unauthorized |  -  |
**403** | Forbidden |  -  |
**404** | Not Found |  -  |
**429** | Rate limited. The provider or Nylas throttled the request. If a provider throttles a request and says how long to wait, the &#x60;Retry-After&#x60; header gives that number of seconds. When the header is missing, retry with exponential backoff. See [429 rate limit errors by provider](/docs/api/errors/400-response/#429-rate-limit-errors-by-provider). |  * Retry-After - The number of seconds to wait before retrying, rounded up. Present only when the provider, or Nylas for an Agent Account send, said how long to wait. <br>  |
**504** | Provider Failure |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

