# nylas_python_sdk.TrackingEventsApi

All URIs are relative to *https://api.us.nylas.com*

Method | HTTP request | Description
------------- | ------------- | -------------
[**get_message_tracking_events**](TrackingEventsApi.md#get_message_tracking_events) | **GET** /v3/activity/tracking/messages/{message_id} | Return a message&#39;s opens and clicks
[**get_tracking_breakdown**](TrackingEventsApi.md#get_tracking_breakdown) | **GET** /v3/metrics/tracking | Return engagement by domain or sender
[**get_tracking_event**](TrackingEventsApi.md#get_tracking_event) | **GET** /v3/activity/tracking/{event_id} | Return a tracking event
[**get_tracking_summary**](TrackingEventsApi.md#get_tracking_summary) | **GET** /v3/metrics/tracking/summary | Return an engagement summary
[**get_tracking_timeseries**](TrackingEventsApi.md#get_tracking_timeseries) | **GET** /v3/metrics/tracking/timeseries | Return engagement over time
[**list_tracking_events**](TrackingEventsApi.md#list_tracking_events) | **GET** /v3/activity/tracking | List tracking events


# **get_message_tracking_events**
> GetMessageTrackingEvents200Response get_message_tracking_events(message_id)

**Synchronous variant:** `get_message_tracking_events_sync(...)` — same parameters and return type, but blocks until completion instead of requiring `await`.

Return a message's opens and clicks

Returns engagement for one message: how many times it was opened, when it was first and last
opened, and how many clicks each link got. Opens and clicks are counted per message, not per
recipient. Covers messages sent in the last 90 days.

### Example

* Bearer (NYLAS_API_KEY) Authentication (NYLAS_API_KEY):

```python
import nylas_python_sdk
from nylas_python_sdk.models.get_message_tracking_events200_response import GetMessageTrackingEvents200Response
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
    api_instance = nylas_python_sdk.TrackingEventsApi(api_client)
    message_id = '5a8f7b2e-3c1d-4e9f-8a6b-2d4c6e8f0a1b' # str | The ID of the message. Percent-encode it in the path.

    try:
        # Return a message's opens and clicks
        api_response = await api_instance.get_message_tracking_events(message_id)
        print("The response of TrackingEventsApi->get_message_tracking_events:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling TrackingEventsApi->get_message_tracking_events: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **message_id** | **str**| The ID of the message. Percent-encode it in the path. | 

### Return type

[**GetMessageTrackingEvents200Response**](GetMessageTrackingEvents200Response.md)

### Authorization

[NYLAS_API_KEY](../README.md#NYLAS_API_KEY)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | Success. Returns the message&#39;s opens and clicks. |  -  |
**401** | Unauthorized. The request has no valid API key. |  -  |
**403** | Forbidden. The request used a grant access token, or an API key that doesn&#39;t have the required permission. These endpoints need your application&#39;s API key. |  -  |
**404** | Not found. Nylas has no tracking activity for this ID in the last 90 days. |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **get_tracking_breakdown**
> GetTrackingBreakdown200Response get_tracking_breakdown(group_by=group_by, sort=sort, limit=limit, start=start, end=end, sending_domain=sending_domain)

**Synchronous variant:** `get_tracking_breakdown_sync(...)` — same parameters and return type, but blocks until completion instead of requiring `await`.

Return engagement by domain or sender

Returns open and click counts and rates grouped by sending domain or sender address. Use it to
compare engagement across your domains and Agent Accounts. Rows are sorted by the number of
messages sent with open tracking by default.

### Example

* Bearer (NYLAS_API_KEY) Authentication (NYLAS_API_KEY):

```python
import nylas_python_sdk
from nylas_python_sdk.models.get_tracking_breakdown200_response import GetTrackingBreakdown200Response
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
    api_instance = nylas_python_sdk.TrackingEventsApi(api_client)
    group_by = 'sending_domain' # str | What to group by. `agent_account` groups by the sender email address. (optional) (default to 'sending_domain')
    sort = 'tracked_opens:desc' # str | The sort order, as `<key>:<asc|desc>`. The key is one of `key`, `tracked_opens`, `tracked_links`, `open_rate`, or `click_rate`. (optional) (default to 'tracked_opens:desc')
    limit = 25 # int | The maximum number of rows to return. When there are more groups, the rest are combined into one final row with the key `(others)`. (optional) (default to 25)
    start = '2026-10-01' # date | The first day of the window, as a UTC date in `YYYY-MM-DD` format. Defaults to six days before `end`, so the default window covers 7 days. A window can cover up to 365 days. (optional)
    end = '2026-10-30' # date | The last day of the window, as a UTC date in `YYYY-MM-DD` format. Defaults to today. Today is included as a partial day. (optional)
    sending_domain = 'mail.example.com' # str | Return only data for messages sent from this domain. (optional)

    try:
        # Return engagement by domain or sender
        api_response = await api_instance.get_tracking_breakdown(group_by=group_by, sort=sort, limit=limit, start=start, end=end, sending_domain=sending_domain)
        print("The response of TrackingEventsApi->get_tracking_breakdown:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling TrackingEventsApi->get_tracking_breakdown: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **group_by** | **str**| What to group by. &#x60;agent_account&#x60; groups by the sender email address. | [optional] [default to &#39;sending_domain&#39;]
 **sort** | **str**| The sort order, as &#x60;&lt;key&gt;:&lt;asc|desc&gt;&#x60;. The key is one of &#x60;key&#x60;, &#x60;tracked_opens&#x60;, &#x60;tracked_links&#x60;, &#x60;open_rate&#x60;, or &#x60;click_rate&#x60;. | [optional] [default to &#39;tracked_opens:desc&#39;]
 **limit** | **int**| The maximum number of rows to return. When there are more groups, the rest are combined into one final row with the key &#x60;(others)&#x60;. | [optional] [default to 25]
 **start** | **date**| The first day of the window, as a UTC date in &#x60;YYYY-MM-DD&#x60; format. Defaults to six days before &#x60;end&#x60;, so the default window covers 7 days. A window can cover up to 365 days. | [optional] 
 **end** | **date**| The last day of the window, as a UTC date in &#x60;YYYY-MM-DD&#x60; format. Defaults to today. Today is included as a partial day. | [optional] 
 **sending_domain** | **str**| Return only data for messages sent from this domain. | [optional] 

### Return type

[**GetTrackingBreakdown200Response**](GetTrackingBreakdown200Response.md)

### Authorization

[NYLAS_API_KEY](../README.md#NYLAS_API_KEY)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | Success. Returns one row per group. |  -  |
**400** | Bad request. A query parameter isn&#39;t valid. |  -  |
**401** | Unauthorized. The request has no valid API key. |  -  |
**403** | Forbidden. The request used a grant access token, or an API key that doesn&#39;t have the required permission. These endpoints need your application&#39;s API key. |  -  |
**500** | Internal server error. Nylas couldn&#39;t read the data for this request. |  -  |
**503** | Service unavailable. Tracking metrics aren&#39;t available. |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **get_tracking_event**
> GetTrackingEvent200Response get_tracking_event(event_id)

**Synchronous variant:** `get_tracking_event_sync(...)` — same parameters and return type, but blocks until completion instead of requiring `await`.

Return a tracking event

Returns one open or link click by its ID.

### Example

* Bearer (NYLAS_API_KEY) Authentication (NYLAS_API_KEY):

```python
import nylas_python_sdk
from nylas_python_sdk.models.get_tracking_event200_response import GetTrackingEvent200Response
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
    api_instance = nylas_python_sdk.TrackingEventsApi(api_client)
    event_id = '1110f3b5fa7cc381421942082f1e8c8fe2b85f0072b6c67b123a2bf4d8286848' # str | The ID of the event, as returned in the event's `id` field.

    try:
        # Return a tracking event
        api_response = await api_instance.get_tracking_event(event_id)
        print("The response of TrackingEventsApi->get_tracking_event:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling TrackingEventsApi->get_tracking_event: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **event_id** | **str**| The ID of the event, as returned in the event&#39;s &#x60;id&#x60; field. | 

### Return type

[**GetTrackingEvent200Response**](GetTrackingEvent200Response.md)

### Authorization

[NYLAS_API_KEY](../README.md#NYLAS_API_KEY)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | Success. Returns the tracking event. |  -  |
**401** | Unauthorized. The request has no valid API key. |  -  |
**403** | Forbidden. The request used a grant access token, or an API key that doesn&#39;t have the required permission. These endpoints need your application&#39;s API key. |  -  |
**404** | Not found. Nylas has no tracking activity for this ID in the last 90 days. |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **get_tracking_summary**
> GetTrackingSummary200Response get_tracking_summary(start=start, end=end, sending_domain=sending_domain)

**Synchronous variant:** `get_tracking_summary_sync(...)` — same parameters and return type, but blocks until completion instead of requiring `await`.

Return an engagement summary

Returns your open and click rates for a date window, compared with the previous window of the
same length, with the counts behind them. Use it to see whether engagement is going up or down.

The open rate is the share of messages with open tracking that were opened at least once. Treat
it as a trend rather than an exact count: some mail clients and privacy features load images
automatically, which counts as an open. Messages count on the day they were sent, so rates for
recent days keep rising as recipients open them.

### Example

* Bearer (NYLAS_API_KEY) Authentication (NYLAS_API_KEY):

```python
import nylas_python_sdk
from nylas_python_sdk.models.get_tracking_summary200_response import GetTrackingSummary200Response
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
    api_instance = nylas_python_sdk.TrackingEventsApi(api_client)
    start = '2026-10-01' # date | The first day of the window, as a UTC date in `YYYY-MM-DD` format. Defaults to six days before `end`, so the default window covers 7 days. A window can cover up to 365 days. (optional)
    end = '2026-10-30' # date | The last day of the window, as a UTC date in `YYYY-MM-DD` format. Defaults to today. Today is included as a partial day. (optional)
    sending_domain = 'mail.example.com' # str | Return only data for messages sent from this domain. (optional)

    try:
        # Return an engagement summary
        api_response = await api_instance.get_tracking_summary(start=start, end=end, sending_domain=sending_domain)
        print("The response of TrackingEventsApi->get_tracking_summary:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling TrackingEventsApi->get_tracking_summary: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **start** | **date**| The first day of the window, as a UTC date in &#x60;YYYY-MM-DD&#x60; format. Defaults to six days before &#x60;end&#x60;, so the default window covers 7 days. A window can cover up to 365 days. | [optional] 
 **end** | **date**| The last day of the window, as a UTC date in &#x60;YYYY-MM-DD&#x60; format. Defaults to today. Today is included as a partial day. | [optional] 
 **sending_domain** | **str**| Return only data for messages sent from this domain. | [optional] 

### Return type

[**GetTrackingSummary200Response**](GetTrackingSummary200Response.md)

### Authorization

[NYLAS_API_KEY](../README.md#NYLAS_API_KEY)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | Success. Returns the summary. |  -  |
**400** | Bad request. A query parameter isn&#39;t valid. |  -  |
**401** | Unauthorized. The request has no valid API key. |  -  |
**403** | Forbidden. The request used a grant access token, or an API key that doesn&#39;t have the required permission. These endpoints need your application&#39;s API key. |  -  |
**500** | Internal server error. Nylas couldn&#39;t read the data for this request. |  -  |
**503** | Service unavailable. Tracking metrics aren&#39;t available. |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **get_tracking_timeseries**
> GetTrackingTimeseries200Response get_tracking_timeseries(start=start, end=end, sending_domain=sending_domain, granularity=granularity)

**Synchronous variant:** `get_tracking_timeseries_sync(...)` — same parameters and return type, but blocks until completion instead of requiring `await`.

Return engagement over time

Returns open and click counts and rates bucketed by day, week, or month. Use it to compare
engagement across date ranges and to see how a campaign performed against earlier sends. A
window can cover up to 365 days.

### Example

* Bearer (NYLAS_API_KEY) Authentication (NYLAS_API_KEY):

```python
import nylas_python_sdk
from nylas_python_sdk.models.get_tracking_timeseries200_response import GetTrackingTimeseries200Response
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
    api_instance = nylas_python_sdk.TrackingEventsApi(api_client)
    start = '2026-10-01' # date | The first day of the window, as a UTC date in `YYYY-MM-DD` format. Defaults to six days before `end`, so the default window covers 7 days. A window can cover up to 365 days. (optional)
    end = '2026-10-30' # date | The last day of the window, as a UTC date in `YYYY-MM-DD` format. Defaults to today. Today is included as a partial day. (optional)
    sending_domain = 'mail.example.com' # str | Return only data for messages sent from this domain. (optional)
    granularity = 'auto' # str | The size of each time bucket. `auto` picks `day` for windows up to 21 days, `week` for windows up to 92 days, and `month` for longer windows. Weeks start on Monday. (optional) (default to 'auto')

    try:
        # Return engagement over time
        api_response = await api_instance.get_tracking_timeseries(start=start, end=end, sending_domain=sending_domain, granularity=granularity)
        print("The response of TrackingEventsApi->get_tracking_timeseries:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling TrackingEventsApi->get_tracking_timeseries: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **start** | **date**| The first day of the window, as a UTC date in &#x60;YYYY-MM-DD&#x60; format. Defaults to six days before &#x60;end&#x60;, so the default window covers 7 days. A window can cover up to 365 days. | [optional] 
 **end** | **date**| The last day of the window, as a UTC date in &#x60;YYYY-MM-DD&#x60; format. Defaults to today. Today is included as a partial day. | [optional] 
 **sending_domain** | **str**| Return only data for messages sent from this domain. | [optional] 
 **granularity** | **str**| The size of each time bucket. &#x60;auto&#x60; picks &#x60;day&#x60; for windows up to 21 days, &#x60;week&#x60; for windows up to 92 days, and &#x60;month&#x60; for longer windows. Weeks start on Monday. | [optional] [default to &#39;auto&#39;]

### Return type

[**GetTrackingTimeseries200Response**](GetTrackingTimeseries200Response.md)

### Authorization

[NYLAS_API_KEY](../README.md#NYLAS_API_KEY)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | Success. Returns one bucket per period. |  -  |
**400** | Bad request. A query parameter isn&#39;t valid. |  -  |
**401** | Unauthorized. The request has no valid API key. |  -  |
**403** | Forbidden. The request used a grant access token, or an API key that doesn&#39;t have the required permission. These endpoints need your application&#39;s API key. |  -  |
**500** | Internal server error. Nylas couldn&#39;t read the data for this request. |  -  |
**503** | Service unavailable. Tracking metrics aren&#39;t available. |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **list_tracking_events**
> ListTrackingEvents200Response list_tracking_events(event_type=event_type, label=label, sending_domain=sending_domain, var_from=var_from, grant_id=grant_id, message_id=message_id, thread_id=thread_id, start=start, end=end, order=order, limit=limit, page_token=page_token)

**Synchronous variant:** `list_tracking_events_sync(...)` — same parameters and return type, but blocks until completion instead of requiring `await`.

List tracking events

Returns opens and link clicks on your tracked messages, newest first. Filter by message, sender,
label, or event type to see who engaged with a campaign and which links they clicked.

Covers transactional and Agent Account sends that had open or link click tracking turned on.
Events are kept for 90 days, and the default window is the last 7 days.

This endpoint is for looking back at events, not for real-time updates. Avoid polling it for new events. To act on each
open or click as it happens, use [webhook notifications](/docs/v3/agent-accounts/monitor-delivery-engagement/#use-webhooks-for-real-time-events).

### Example

* Bearer (NYLAS_API_KEY) Authentication (NYLAS_API_KEY):

```python
import nylas_python_sdk
from nylas_python_sdk.models.list_tracking_events200_response import ListTrackingEvents200Response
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
    api_instance = nylas_python_sdk.TrackingEventsApi(api_client)
    event_type = ['[\"link_clicked\"]'] # List[str] | Return only these event types. Repeat the parameter to include both. (optional)
    label = 'october-newsletter' # str | Return only events for messages sent with this `tracking_options.label`. (optional)
    sending_domain = 'mail.example.com' # str | Return only data for messages sent from this domain. (optional)
    var_from = 'support@example.com' # str | Return only events for messages sent from this email address. (optional)
    grant_id = '0b7e5a6b-0cbd-4a39-b3ba-2b53b1b0a7d6' # str | Return only events for messages sent by this Agent Account grant. (optional)
    message_id = '5a8f7b2e-3c1d-4e9f-8a6b-2d4c6e8f0a1b' # str | Return only events for this message. (optional)
    thread_id = '9c3e1f7a-6b2d-4a8e-b5c4-1e7d3a9f2b6c' # str | Return only events for messages in this Agent Account thread. (optional)
    start = 1792540800 # int | Return events at or after this time, as a Unix timestamp in seconds. Defaults to midnight UTC six days ago, so the default window covers the last 7 days. Activity is kept for 90 days, so an earlier value returns events from the last 90 days only. (optional)
    end = 1793145599 # int | Return events at or before this time, as a Unix timestamp in seconds. Defaults to the time of the request. Must not be earlier than `start`. (optional)
    order = 'desc' # str | The sort order of the results by event time. `desc` returns the newest events first. (optional) (default to 'desc')
    limit = 50 # int | The maximum number of objects to return. See [Pagination](/docs/reference/api/#pagination) for more information. (optional) (default to 50)
    page_token = 'page_token_example' # str | An identifier that specifies which page of data to return. You can get this value from the `next_cursor` response field. See [Pagination](/docs/reference/api/#pagination) for more information. (optional)

    try:
        # List tracking events
        api_response = await api_instance.list_tracking_events(event_type=event_type, label=label, sending_domain=sending_domain, var_from=var_from, grant_id=grant_id, message_id=message_id, thread_id=thread_id, start=start, end=end, order=order, limit=limit, page_token=page_token)
        print("The response of TrackingEventsApi->list_tracking_events:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling TrackingEventsApi->list_tracking_events: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **event_type** | [**List[str]**](str.md)| Return only these event types. Repeat the parameter to include both. | [optional] 
 **label** | **str**| Return only events for messages sent with this &#x60;tracking_options.label&#x60;. | [optional] 
 **sending_domain** | **str**| Return only data for messages sent from this domain. | [optional] 
 **var_from** | **str**| Return only events for messages sent from this email address. | [optional] 
 **grant_id** | **str**| Return only events for messages sent by this Agent Account grant. | [optional] 
 **message_id** | **str**| Return only events for this message. | [optional] 
 **thread_id** | **str**| Return only events for messages in this Agent Account thread. | [optional] 
 **start** | **int**| Return events at or after this time, as a Unix timestamp in seconds. Defaults to midnight UTC six days ago, so the default window covers the last 7 days. Activity is kept for 90 days, so an earlier value returns events from the last 90 days only. | [optional] 
 **end** | **int**| Return events at or before this time, as a Unix timestamp in seconds. Defaults to the time of the request. Must not be earlier than &#x60;start&#x60;. | [optional] 
 **order** | **str**| The sort order of the results by event time. &#x60;desc&#x60; returns the newest events first. | [optional] [default to &#39;desc&#39;]
 **limit** | **int**| The maximum number of objects to return. See [Pagination](/docs/reference/api/#pagination) for more information. | [optional] [default to 50]
 **page_token** | **str**| An identifier that specifies which page of data to return. You can get this value from the &#x60;next_cursor&#x60; response field. See [Pagination](/docs/reference/api/#pagination) for more information. | [optional] 

### Return type

[**ListTrackingEvents200Response**](ListTrackingEvents200Response.md)

### Authorization

[NYLAS_API_KEY](../README.md#NYLAS_API_KEY)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | Success. Returns a page of tracking events. |  -  |
**400** | Bad request. A query parameter or the request body isn&#39;t valid. |  -  |
**401** | Unauthorized. The request has no valid API key. |  -  |
**403** | Forbidden. The request used a grant access token, or an API key that doesn&#39;t have the required permission. These endpoints need your application&#39;s API key. |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

