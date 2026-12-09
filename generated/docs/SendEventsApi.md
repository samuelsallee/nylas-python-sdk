# nylas_python_sdk.SendEventsApi

All URIs are relative to *https://api.us.nylas.com*

Method | HTTP request | Description
------------- | ------------- | -------------
[**get_message_send_events**](SendEventsApi.md#get_message_send_events) | **GET** /v3/activity/send/messages/{message_id} | Return a message&#39;s delivery status
[**get_send_breakdown**](SendEventsApi.md#get_send_breakdown) | **GET** /v3/metrics/send | Return send metrics by domain or sender
[**get_send_event**](SendEventsApi.md#get_send_event) | **GET** /v3/activity/send/{event_id} | Return a send event
[**get_send_summary**](SendEventsApi.md#get_send_summary) | **GET** /v3/metrics/send/summary | Return a sending health summary
[**get_send_timeseries**](SendEventsApi.md#get_send_timeseries) | **GET** /v3/metrics/send/timeseries | Return send metrics over time
[**list_send_events**](SendEventsApi.md#list_send_events) | **GET** /v3/activity/send | List send events


# **get_message_send_events**
> GetMessageSendEvents200Response get_message_send_events(message_id)

**Synchronous variant:** `get_message_send_events_sync(...)` — same parameters and return type, but blocks until completion instead of requiring `await`.

Return a message's delivery status

Returns the delivery timeline of one message for each of its recipients: when Nylas accepted it,
and whether it was delivered, bounced, marked as spam, or rejected. Use it to check whether a message
reached a recipient and, if it didn't, why. Covers messages sent in the last 90 days.

### Example

* Bearer (NYLAS_API_KEY) Authentication (NYLAS_API_KEY):

```python
import nylas_python_sdk
from nylas_python_sdk.models.get_message_send_events200_response import GetMessageSendEvents200Response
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
    api_instance = nylas_python_sdk.SendEventsApi(api_client)
    message_id = '5a8f7b2e-3c1d-4e9f-8a6b-2d4c6e8f0a1b' # str | The ID of the message. Percent-encode it in the path.

    try:
        # Return a message's delivery status
        api_response = await api_instance.get_message_send_events(message_id)
        print("The response of SendEventsApi->get_message_send_events:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling SendEventsApi->get_message_send_events: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **message_id** | **str**| The ID of the message. Percent-encode it in the path. | 

### Return type

[**GetMessageSendEvents200Response**](GetMessageSendEvents200Response.md)

### Authorization

[NYLAS_API_KEY](../README.md#NYLAS_API_KEY)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | Success. Returns the message and each recipient&#39;s events. |  -  |
**401** | Unauthorized. The request has no valid API key. |  -  |
**403** | Forbidden. The request used a grant access token, or an API key that doesn&#39;t have the required permission. These endpoints need your application&#39;s API key. |  -  |
**404** | Not found. Nylas has no send events for this ID in the last 90 days. |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **get_send_breakdown**
> GetSendBreakdown200Response get_send_breakdown(group_by=group_by, sort=sort, limit=limit, start=start, end=end, sending_domain=sending_domain)

**Synchronous variant:** `get_send_breakdown_sync(...)` — same parameters and return type, but blocks until completion instead of requiring `await`.

Return send metrics by domain or sender

Returns send counts and rates grouped by sending domain, sender address, or recipient domain.
Use it to find which of your domains or Agent Accounts has the highest bounce rate, or which
mailbox provider is rejecting your mail. Rows are sorted by sent volume by default.

### Example

* Bearer (NYLAS_API_KEY) Authentication (NYLAS_API_KEY):

```python
import nylas_python_sdk
from nylas_python_sdk.models.get_send_breakdown200_response import GetSendBreakdown200Response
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
    api_instance = nylas_python_sdk.SendEventsApi(api_client)
    group_by = 'sending_domain' # str | What to group by. `agent_account` groups by the sender email address. `recipient_domain` covers the last 90 days at most. (optional) (default to 'sending_domain')
    sort = 'sent:desc' # str | The sort order, as `<key>:<asc|desc>`. The key is one of `key`, `sent`, `delivery_rate`, `bounce_rate`, or `complaint_rate`. (optional) (default to 'sent:desc')
    limit = 25 # int | The maximum number of rows to return. When there are more groups, the rest are combined into one final row with the key `(others)`. (optional) (default to 25)
    start = '2026-10-01' # date | The first day of the window, as a UTC date in `YYYY-MM-DD` format. Defaults to six days before `end`, so the default window covers 7 days. A window can cover up to 365 days. (optional)
    end = '2026-10-30' # date | The last day of the window, as a UTC date in `YYYY-MM-DD` format. Defaults to today. Today is included as a partial day. (optional)
    sending_domain = 'mail.example.com' # str | Return only data for messages sent from this domain. (optional)

    try:
        # Return send metrics by domain or sender
        api_response = await api_instance.get_send_breakdown(group_by=group_by, sort=sort, limit=limit, start=start, end=end, sending_domain=sending_domain)
        print("The response of SendEventsApi->get_send_breakdown:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling SendEventsApi->get_send_breakdown: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **group_by** | **str**| What to group by. &#x60;agent_account&#x60; groups by the sender email address. &#x60;recipient_domain&#x60; covers the last 90 days at most. | [optional] [default to &#39;sending_domain&#39;]
 **sort** | **str**| The sort order, as &#x60;&lt;key&gt;:&lt;asc|desc&gt;&#x60;. The key is one of &#x60;key&#x60;, &#x60;sent&#x60;, &#x60;delivery_rate&#x60;, &#x60;bounce_rate&#x60;, or &#x60;complaint_rate&#x60;. | [optional] [default to &#39;sent:desc&#39;]
 **limit** | **int**| The maximum number of rows to return. When there are more groups, the rest are combined into one final row with the key &#x60;(others)&#x60;. | [optional] [default to 25]
 **start** | **date**| The first day of the window, as a UTC date in &#x60;YYYY-MM-DD&#x60; format. Defaults to six days before &#x60;end&#x60;, so the default window covers 7 days. A window can cover up to 365 days. | [optional] 
 **end** | **date**| The last day of the window, as a UTC date in &#x60;YYYY-MM-DD&#x60; format. Defaults to today. Today is included as a partial day. | [optional] 
 **sending_domain** | **str**| Return only data for messages sent from this domain. | [optional] 

### Return type

[**GetSendBreakdown200Response**](GetSendBreakdown200Response.md)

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

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **get_send_event**
> GetSendEvent200Response get_send_event(event_id)

**Synchronous variant:** `get_send_event_sync(...)` — same parameters and return type, but blocks until completion instead of requiring `await`.

Return a send event

Returns one send event by its ID, such as an event you received earlier from the list endpoint.

### Example

* Bearer (NYLAS_API_KEY) Authentication (NYLAS_API_KEY):

```python
import nylas_python_sdk
from nylas_python_sdk.models.get_send_event200_response import GetSendEvent200Response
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
    api_instance = nylas_python_sdk.SendEventsApi(api_client)
    event_id = '1110f3b5fa7cc381421942082f1e8c8fe2b85f0072b6c67b123a2bf4d8286848' # str | The ID of the event, as returned in the event's `id` field.

    try:
        # Return a send event
        api_response = await api_instance.get_send_event(event_id)
        print("The response of SendEventsApi->get_send_event:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling SendEventsApi->get_send_event: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **event_id** | **str**| The ID of the event, as returned in the event&#39;s &#x60;id&#x60; field. | 

### Return type

[**GetSendEvent200Response**](GetSendEvent200Response.md)

### Authorization

[NYLAS_API_KEY](../README.md#NYLAS_API_KEY)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | Success. Returns the send event. |  -  |
**401** | Unauthorized. The request has no valid API key. |  -  |
**403** | Forbidden. The request used a grant access token, or an API key that doesn&#39;t have the required permission. These endpoints need your application&#39;s API key. |  -  |
**404** | Not found. Nylas has no send events for this ID in the last 90 days. |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **get_send_summary**
> GetSendSummary200Response get_send_summary(start=start, end=end, sending_domain=sending_domain)

**Synchronous variant:** `get_send_summary_sync(...)` — same parameters and return type, but blocks until completion instead of requiring `await`.

Return a sending health summary

Returns your delivery, bounce, and complaint rates for a date window, compared with the previous
window of the same length, plus an overall health grade for the last 7 days. When health is
`at_risk` or `critical`, `findings` points to the likely cause, such as one recipient domain
bouncing most of your mail, and gives you a filter for the events behind it.

Messages count on the day they were sent, so the rates for recent days can still change as
delivery results arrive.

### Example

* Bearer (NYLAS_API_KEY) Authentication (NYLAS_API_KEY):

```python
import nylas_python_sdk
from nylas_python_sdk.models.get_send_summary200_response import GetSendSummary200Response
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
    api_instance = nylas_python_sdk.SendEventsApi(api_client)
    start = '2026-10-01' # date | The first day of the window, as a UTC date in `YYYY-MM-DD` format. Defaults to six days before `end`, so the default window covers 7 days. A window can cover up to 365 days. (optional)
    end = '2026-10-30' # date | The last day of the window, as a UTC date in `YYYY-MM-DD` format. Defaults to today. Today is included as a partial day. (optional)
    sending_domain = 'mail.example.com' # str | Return only data for messages sent from this domain. (optional)

    try:
        # Return a sending health summary
        api_response = await api_instance.get_send_summary(start=start, end=end, sending_domain=sending_domain)
        print("The response of SendEventsApi->get_send_summary:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling SendEventsApi->get_send_summary: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **start** | **date**| The first day of the window, as a UTC date in &#x60;YYYY-MM-DD&#x60; format. Defaults to six days before &#x60;end&#x60;, so the default window covers 7 days. A window can cover up to 365 days. | [optional] 
 **end** | **date**| The last day of the window, as a UTC date in &#x60;YYYY-MM-DD&#x60; format. Defaults to today. Today is included as a partial day. | [optional] 
 **sending_domain** | **str**| Return only data for messages sent from this domain. | [optional] 

### Return type

[**GetSendSummary200Response**](GetSendSummary200Response.md)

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

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **get_send_timeseries**
> GetSendTimeseries200Response get_send_timeseries(start=start, end=end, sending_domain=sending_domain, granularity=granularity)

**Synchronous variant:** `get_send_timeseries_sync(...)` — same parameters and return type, but blocks until completion instead of requiring `await`.

Return send metrics over time

Returns sent, delivered, bounced, and complaint counts with bounce and complaint rates, bucketed
by day, week, or month. Use it to chart how your sending changes over a date range and to spot
the day a problem started. A window can cover up to 365 days.

### Example

* Bearer (NYLAS_API_KEY) Authentication (NYLAS_API_KEY):

```python
import nylas_python_sdk
from nylas_python_sdk.models.get_send_timeseries200_response import GetSendTimeseries200Response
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
    api_instance = nylas_python_sdk.SendEventsApi(api_client)
    start = '2026-10-01' # date | The first day of the window, as a UTC date in `YYYY-MM-DD` format. Defaults to six days before `end`, so the default window covers 7 days. A window can cover up to 365 days. (optional)
    end = '2026-10-30' # date | The last day of the window, as a UTC date in `YYYY-MM-DD` format. Defaults to today. Today is included as a partial day. (optional)
    sending_domain = 'mail.example.com' # str | Return only data for messages sent from this domain. (optional)
    granularity = 'auto' # str | The size of each time bucket. `auto` picks `day` for windows up to 21 days, `week` for windows up to 92 days, and `month` for longer windows. Weeks start on Monday. (optional) (default to 'auto')

    try:
        # Return send metrics over time
        api_response = await api_instance.get_send_timeseries(start=start, end=end, sending_domain=sending_domain, granularity=granularity)
        print("The response of SendEventsApi->get_send_timeseries:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling SendEventsApi->get_send_timeseries: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **start** | **date**| The first day of the window, as a UTC date in &#x60;YYYY-MM-DD&#x60; format. Defaults to six days before &#x60;end&#x60;, so the default window covers 7 days. A window can cover up to 365 days. | [optional] 
 **end** | **date**| The last day of the window, as a UTC date in &#x60;YYYY-MM-DD&#x60; format. Defaults to today. Today is included as a partial day. | [optional] 
 **sending_domain** | **str**| Return only data for messages sent from this domain. | [optional] 
 **granularity** | **str**| The size of each time bucket. &#x60;auto&#x60; picks &#x60;day&#x60; for windows up to 21 days, &#x60;week&#x60; for windows up to 92 days, and &#x60;month&#x60; for longer windows. Weeks start on Monday. | [optional] [default to &#39;auto&#39;]

### Return type

[**GetSendTimeseries200Response**](GetSendTimeseries200Response.md)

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

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **list_send_events**
> ListSendEvents200Response list_send_events(event_type=event_type, bounce_class=bounce_class, recipient=recipient, recipient_domain=recipient_domain, sending_domain=sending_domain, var_from=var_from, grant_id=grant_id, message_id=message_id, thread_id=thread_id, start=start, end=end, order=order, limit=limit, page_token=page_token)

**Synchronous variant:** `list_send_events_sync(...)` — same parameters and return type, but blocks until completion instead of requiring `await`.

List send events

Returns what happened to your messages, one event per recipient: accepted, delivered, bounced,
marked as spam, or rejected. Filter by recipient, message, sender, or event type to find out why
a message didn't reach someone, or to list every hard bounce from a sending domain.

Covers transactional and Agent Account sends. Events are kept for 90 days, and the default window
is the last 7 days. Results are sorted by event time, newest first.

This endpoint is for looking back at events, not for real-time updates. Avoid polling it for new events. To act on each
delivery outcome as it happens, use [webhook notifications](/docs/v3/agent-accounts/monitor-delivery-engagement/#use-webhooks-for-real-time-events).

### Example

* Bearer (NYLAS_API_KEY) Authentication (NYLAS_API_KEY):

```python
import nylas_python_sdk
from nylas_python_sdk.models.list_send_events200_response import ListSendEvents200Response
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
    api_instance = nylas_python_sdk.SendEventsApi(api_client)
    event_type = ['[\"bounced\"]'] # List[str] | Return only these event types. Repeat the parameter to include more than one. (optional)
    bounce_class = 'bounce_class_example' # str | Return only bounces of this class. (optional)
    recipient = 'leyah@example.org' # str | Return only events for this recipient email address. (optional)
    recipient_domain = 'example.org' # str | Return only events for recipients at this domain. (optional)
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
        # List send events
        api_response = await api_instance.list_send_events(event_type=event_type, bounce_class=bounce_class, recipient=recipient, recipient_domain=recipient_domain, sending_domain=sending_domain, var_from=var_from, grant_id=grant_id, message_id=message_id, thread_id=thread_id, start=start, end=end, order=order, limit=limit, page_token=page_token)
        print("The response of SendEventsApi->list_send_events:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling SendEventsApi->list_send_events: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **event_type** | [**List[str]**](str.md)| Return only these event types. Repeat the parameter to include more than one. | [optional] 
 **bounce_class** | **str**| Return only bounces of this class. | [optional] 
 **recipient** | **str**| Return only events for this recipient email address. | [optional] 
 **recipient_domain** | **str**| Return only events for recipients at this domain. | [optional] 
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

[**ListSendEvents200Response**](ListSendEvents200Response.md)

### Authorization

[NYLAS_API_KEY](../README.md#NYLAS_API_KEY)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | Success. Returns a page of send events. |  -  |
**400** | Bad request. A query parameter or the request body isn&#39;t valid. |  -  |
**401** | Unauthorized. The request has no valid API key. |  -  |
**403** | Forbidden. The request used a grant access token, or an API key that doesn&#39;t have the required permission. These endpoints need your application&#39;s API key. |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

