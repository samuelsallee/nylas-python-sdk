# nylas_python_sdk.MessagesApi

All URIs are relative to *https://api.us.nylas.com*

Method | HTTP request | Description
------------- | ------------- | -------------
[**clean_messages**](MessagesApi.md#clean_messages) | **PUT** /v3/grants/{grant_id}/messages/clean | Clean messages
[**delete_a_scheduled_message**](MessagesApi.md#delete_a_scheduled_message) | **DELETE** /v3/grants/{grant_id}/messages/schedules/{scheduleId} | Cancel a scheduled message
[**delete_message**](MessagesApi.md#delete_message) | **DELETE** /v3/grants/{grant_id}/messages/{message_id} | Delete a message
[**get_messages**](MessagesApi.md#get_messages) | **GET** /v3/grants/{grant_id}/messages | Return all Messages
[**get_messages_id**](MessagesApi.md#get_messages_id) | **GET** /v3/grants/{grant_id}/messages/{message_id} | Return a Message
[**get_schedule_by_id**](MessagesApi.md#get_schedule_by_id) | **GET** /v3/grants/{grant_id}/messages/schedules/{scheduleId} | Return a scheduled message
[**get_schedules**](MessagesApi.md#get_schedules) | **GET** /v3/grants/{grant_id}/messages/schedules | Return scheduled messages
[**put_messages_id**](MessagesApi.md#put_messages_id) | **PUT** /v3/grants/{grant_id}/messages/{message_id} | Update message attributes
[**send_message**](MessagesApi.md#send_message) | **POST** /v3/grants/{grant_id}/messages/send | Send a Message


# **clean_messages**
> InlineObject33 clean_messages(grant_id, select=select, shared_from=shared_from, clean_messages_request=clean_messages_request)

**Synchronous variant:** `clean_messages_sync(...)` — same parameters and return type, but blocks until completion instead of requiring `await`.

Clean messages

Removes extra information from structured messages.

**Note**: Nylas removes all extra information, such as HTML `script` and `style` tags, regardless
of the configuration.

You can use the cleaned text to train AI and machine learning models with email data, pass
email content to a large language model (LLM), or trigger automations.

Nylas cleans messages when you make the request, and doesn't cache or store the cleaned text.
Nylas doesn't use your messages or the cleaned text to train models.

### Example

* Bearer (NYLAS_ACCESS_TOKEN) Authentication (ACCESS_TOKEN):
* Bearer (NYLAS_API_KEY) Authentication (NYLAS_API_KEY):

```python
import nylas_python_sdk
from nylas_python_sdk.models.clean_messages_request import CleanMessagesRequest
from nylas_python_sdk.models.inline_object33 import InlineObject33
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
    api_instance = nylas_python_sdk.MessagesApi(api_client)
    grant_id = 'grant_id_example' # str | ID of the grant to access. Use `/me/` to refer to the grant associated with an access token.
    select = 'select_example' # str | Specify fields that you want Nylas to return, as a comma-separated list (for example, `select=id,updated_at`). This allows you to receive only the portion of object data that you're interested in. You can use `select` to optimize response size and reduce latency by limiting queries to only the information that you need. (optional)
    shared_from = 'shared_from_example' # str | (Microsoft only) When provided, Nylas returns items that were shared from the specified email address. It also accepts grant ID. This parameter only accepts single email address or grant ID. Check out the [Shared folders](/docs/provider-guides/microsoft/shared-folders) guide for more information. (optional)
    clean_messages_request = nylas_python_sdk.CleanMessagesRequest() # CleanMessagesRequest |  (optional)

    try:
        # Clean messages
        api_response = await api_instance.clean_messages(grant_id, select=select, shared_from=shared_from, clean_messages_request=clean_messages_request)
        print("The response of MessagesApi->clean_messages:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling MessagesApi->clean_messages: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **grant_id** | **str**| ID of the grant to access. Use &#x60;/me/&#x60; to refer to the grant associated with an access token. | 
 **select** | **str**| Specify fields that you want Nylas to return, as a comma-separated list (for example, &#x60;select&#x3D;id,updated_at&#x60;). This allows you to receive only the portion of object data that you&#39;re interested in. You can use &#x60;select&#x60; to optimize response size and reduce latency by limiting queries to only the information that you need. | [optional] 
 **shared_from** | **str**| (Microsoft only) When provided, Nylas returns items that were shared from the specified email address. It also accepts grant ID. This parameter only accepts single email address or grant ID. Check out the [Shared folders](/docs/provider-guides/microsoft/shared-folders) guide for more information. | [optional] 
 **clean_messages_request** | [**CleanMessagesRequest**](CleanMessagesRequest.md)|  | [optional] 

### Return type

[**InlineObject33**](InlineObject33.md)

### Authorization

[ACCESS_TOKEN](../README.md#ACCESS_TOKEN), [NYLAS_API_KEY](../README.md#NYLAS_API_KEY)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | Clean message response |  -  |
**400** | Bad Request |  -  |
**401** | Unauthorized |  -  |
**403** | Forbidden |  -  |
**404** | Not Found |  -  |
**429** | Rate limited. The provider or Nylas throttled the request. If a provider throttles a request and says how long to wait, the &#x60;Retry-After&#x60; header gives that number of seconds. When the header is missing, retry with exponential backoff. See [429 rate limit errors by provider](/docs/api/errors/400-response/#429-rate-limit-errors-by-provider). |  * Retry-After - The number of seconds to wait before retrying, rounded up. Present only when the provider, or Nylas for an Agent Account send, said how long to wait. <br>  |
**504** | Provider Failure |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **delete_a_scheduled_message**
> InlineObject36 delete_a_scheduled_message(schedule_id, grant_id)

**Synchronous variant:** `delete_a_scheduled_message_sync(...)` — same parameters and return type, but blocks until completion instead of requiring `await`.

Cancel a scheduled message

Cancels the send schedule for a scheduled message. You can use this endpoint up to 10 seconds before
the message has reached its `send_at` time. If you make a `DELETE` request less than 10 seconds
before the `send_at` time, Nylas cannot guarantee the schedule will be cancelled successfully.

### Example

* Bearer (NYLAS_ACCESS_TOKEN) Authentication (ACCESS_TOKEN):
* Bearer (NYLAS_API_KEY) Authentication (NYLAS_API_KEY):

```python
import nylas_python_sdk
from nylas_python_sdk.models.inline_object36 import InlineObject36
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
    api_instance = nylas_python_sdk.MessagesApi(api_client)
    schedule_id = 'schedule_id_example' # str | The ID of the send schedule you want to cancel.
    grant_id = 'grant_id_example' # str | ID of the grant to access. Use `/me/` to refer to the grant associated with an access token.

    try:
        # Cancel a scheduled message
        api_response = await api_instance.delete_a_scheduled_message(schedule_id, grant_id)
        print("The response of MessagesApi->delete_a_scheduled_message:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling MessagesApi->delete_a_scheduled_message: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **schedule_id** | **str**| The ID of the send schedule you want to cancel. | 
 **grant_id** | **str**| ID of the grant to access. Use &#x60;/me/&#x60; to refer to the grant associated with an access token. | 

### Return type

[**InlineObject36**](InlineObject36.md)

### Authorization

[ACCESS_TOKEN](../README.md#ACCESS_TOKEN), [NYLAS_API_KEY](../README.md#NYLAS_API_KEY)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**202** | Schedule Deleted |  -  |
**401** | Unauthorized |  -  |
**403** | Forbidden |  -  |
**404** | Not Found |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **delete_message**
> DeleteBookingsId200Response delete_message(grant_id, message_id, hard_delete=hard_delete, shared_from=shared_from)

**Synchronous variant:** `delete_message_sync(...)` — same parameters and return type, but blocks until completion instead of requiring `await`.

Delete a message

Deletes the specified message. If `hard_delete` is not defined or is `false`, Nylas moves the
message to the user's Trash folder.

If you set `hard_delete` to `true` and hard delete isn't enabled for your application in the
Nylas Dashboard, Nylas returns a `403` error.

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
    api_instance = nylas_python_sdk.MessagesApi(api_client)
    grant_id = 'nyla@example.com' # str | ID of the grant to access. You can also use the email address associated with the grant, or use `/me/` to refer to the grant associated with an access token.
    message_id = 'message_id_example' # str | ID of the message to access. We recommend you URL-encode this field, or you might receive a [`404` error](/docs/api/errors/400-response/) if the ID contains special characters (for example, `#`).
    hard_delete = False # bool | When `true`, Nylas immediately deletes the specified message instead of sending it to the user's Trash folder. This operation is irreversible.  To use this query parameter, you need to turn on \"Enable hard delete\" in the [Nylas Dashboard](https://dashboard.nylas.com/?utm_source=docs&utm_content=docs-hard-delete) under **Customizations > API**. (optional) (default to False)
    shared_from = 'shared_from_example' # str | (Microsoft only) When provided, Nylas returns items that were shared from the specified email address. It also accepts grant ID. This parameter only accepts single email address or grant ID. Check out the [Shared folders](/docs/provider-guides/microsoft/shared-folders) guide for more information. (optional)

    try:
        # Delete a message
        api_response = await api_instance.delete_message(grant_id, message_id, hard_delete=hard_delete, shared_from=shared_from)
        print("The response of MessagesApi->delete_message:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling MessagesApi->delete_message: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **grant_id** | **str**| ID of the grant to access. You can also use the email address associated with the grant, or use &#x60;/me/&#x60; to refer to the grant associated with an access token. | 
 **message_id** | **str**| ID of the message to access. We recommend you URL-encode this field, or you might receive a [&#x60;404&#x60; error](/docs/api/errors/400-response/) if the ID contains special characters (for example, &#x60;#&#x60;). | 
 **hard_delete** | **bool**| When &#x60;true&#x60;, Nylas immediately deletes the specified message instead of sending it to the user&#39;s Trash folder. This operation is irreversible.  To use this query parameter, you need to turn on \&quot;Enable hard delete\&quot; in the [Nylas Dashboard](https://dashboard.nylas.com/?utm_source&#x3D;docs&amp;utm_content&#x3D;docs-hard-delete) under **Customizations &gt; API**. | [optional] [default to False]
 **shared_from** | **str**| (Microsoft only) When provided, Nylas returns items that were shared from the specified email address. It also accepts grant ID. This parameter only accepts single email address or grant ID. Check out the [Shared folders](/docs/provider-guides/microsoft/shared-folders) guide for more information. | [optional] 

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

# **get_messages**
> InlineObject31 get_messages(grant_id, any_email=any_email, bcc=bcc, cc=cc, fields=fields, var_from=var_from, has_attachment=has_attachment, var_in=var_in, limit=limit, metadata_pair=metadata_pair, modified_after=modified_after, modified_before=modified_before, order_direction=order_direction, page_token=page_token, query_imap=query_imap, received_after=received_after, received_before=received_before, search_query_native=search_query_native, select=select, shared_from=shared_from, starred=starred, subject=subject, thread_id=thread_id, to=to, unread=unread)

**Synchronous variant:** `get_messages_sync(...)` — same parameters and return type, but blocks until completion instead of requiring `await`.

Return all Messages

Returns all messages using [standard pagination](/docs/reference/api/#pagination).

<div id="admonition-warning">
⚠️ <b>Your users receive a large number of messages</b>. If you encounter
<a href="/docs/api/errors/400-response/"><code>429</code> errors</a> or provider
<a href="/docs/dev-guide/platform/rate-limits/">rate limits</a> when listing messages, Nylas
recommends you set the <code>limit</code> parameter to 20 and add
<a href="#query-parameters">query parameters</a> to your request to
limit the results.</div>

### Example

* Bearer (NYLAS_ACCESS_TOKEN) Authentication (ACCESS_TOKEN):
* Bearer (NYLAS_API_KEY) Authentication (NYLAS_API_KEY):

```python
import nylas_python_sdk
from nylas_python_sdk.models.inline_object31 import InlineObject31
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
    api_instance = nylas_python_sdk.MessagesApi(api_client)
    grant_id = 'nyla@example.com' # str | ID of the grant to access. You can also use the email address associated with the grant, or use `/me/` to refer to the grant associated with an access token.
    any_email = 'any_email_example' # str | Return messages that were sent to or received from this comma-separated list of email addresses (for example, `leyah@example.com,nyla@example.com`). Nylas returns messages that contain one of the specified email addresses in the To, From, CC, or BCC fields. You can specify up to 25 email addresses per request. (optional)
    bcc = 'bcc_example' # str | Return messages that include the specified email address in the BCC list. Because most SMTP gateways remove BCC information, Nylas usually returns messages sent from the current grant.  For Microsoft grants, Nylas sometimes doesn't return messages that satisfy the conditions of this query parameter. This is because of a limitation on the provider. Instead, you can use the `thread_id` to retrieve a specific conversation. (optional)
    cc = 'cc_example' # str | Return messages that include the specified email address in the CC list.  For Microsoft grants, Nylas sometimes doesn't return messages that satisfy the conditions of this query parameter. This is because of a limitation on the provider. Instead, you can use the `thread_id` to retrieve a specific conversation. (optional)
    fields = 'standard' # str | Return the specified data for each message.  - `standard`: Returns the standard message payload. - `include_headers`: Returns messages and their full set of headers. - `include_basic_headers`: Returns messages with only the three RFC threading headers   (`Message-ID`, `In-Reply-To`, `References`) in the `headers` array. Use this option when you   only need to track message identity and thread relationships — payload size is significantly   smaller than `include_headers`. - `include_tracking_options`: Returns messages and their [tracking settings](/docs/v3/email/message-tracking/). - `include_junk_reason`: (Agent Accounts only) Returns messages with the `junk_reason` object on   messages in the Junk folder. - `raw_mime`: Returns the `grant_id`, `object`, `id`, and `raw_mime` fields for each message. (optional) (default to 'standard')
    var_from = 'var_from_example' # str | Return messages sent from the specified email address. If you want to filter for messages sent from the current grant, use the `in` query parameter and specify the Sent folder instead.  For Microsoft grants, Nylas sometimes doesn't return messages that satisfy the conditions of this query parameter. This is because of a limitation on the provider. Instead, you can use the `thread_id` to retrieve a specific conversation. (optional)
    has_attachment = True # bool | When `true`, Nylas returns messages that include attachments. (optional)
    var_in = 'var_in_example' # str | Return messages in the specified folder or label, by folder ID. Required when using `shared_from` or `query_imap`. (optional)
    limit = 50 # int | The maximum number of objects to return. See [Pagination](/docs/reference/api/#pagination) for more information. (optional) (default to 50)
    metadata_pair = 'metadata_pair_example' # str | Pass one indexed metadata key/value pair (for example, `?metadata_pair=key1:value`) to search for objects. The key must be `key1`, `key2`, `key3`, `key4`, or `key5`. See [Metadata](/docs/reference/api/#metadata) for more information. (optional)
    modified_after = 56 # int | (EWS only) Return messages modified after the specified time, in seconds using the Unix timestamp format. (optional)
    modified_before = 56 # int | (EWS only) Return messages modified before the specified time, in seconds using the Unix timestamp format. (optional)
    order_direction = 'asc' # str | Use with `metadata_pair` only. Orders the results by when metadata was first set on each message. `asc` returns the oldest first and `desc` returns the newest first. Pass the same value with `page_token` on every page. (optional) (default to 'asc')
    page_token = 'page_token_example' # str | An identifier that specifies which page of data to return. You can get this value from the `next_cursor` response field. See [Pagination](/docs/reference/api/#pagination) for more information. (optional)
    query_imap = False # bool | (IMAP, Yahoo, and iCloud only) When `true`, Nylas queries the IMAP server directly instead of the Nylas database. You also need to set the `in` query parameter in your request so Nylas knows which folder to query. (optional) (default to False)
    received_after = 56 # int | Return messages received after the specified time, in seconds using the Unix timestamp format. (optional)
    received_before = 56 # int | Return messages received before the specified time, in seconds using the Unix timestamp format. (optional)
    search_query_native = 'charger%20OR%20station' # str | Specify a URL-encoded search query. Connected providers use their provider-specific syntax, while Nylas Agent Accounts use Nylas full-text search syntax. The query parameters that you can use alongside `search_query_native` depend on the provider:  - **Google**: `in`, `limit`, and `page_token` - **Microsoft**: `in`, `limit`, and `page_token` - **IMAP/Yahoo/iCloud**: Any parameter - **EWS**: Any parameter _except_ `thread_id` - **Nylas Agent Accounts**: Any other parameter supported for Agent Accounts by this endpoint  For an overview of searching messages and threads with `search_query_native` across providers, see [Searching with Nylas](/docs/dev-guide/best-practices/search/#search-messages-and-threads-using-search_query_native). If you're using a Nylas Agent Account, see [Email search for Agent Accounts](/docs/v3/agent-accounts/email-search/) for the complete Nylas search syntax, examples, and limits. (optional)
    select = 'select_example' # str | Specify fields that you want Nylas to return, as a comma-separated list (for example, `select=id,updated_at`). This allows you to receive only the portion of object data that you're interested in. You can use `select` to optimize response size and reduce latency by limiting queries to only the information that you need. (optional)
    shared_from = 'shared_from_example' # str | (Microsoft only) When provided, Nylas returns items that were shared from the specified email address. It also accepts grant ID. This parameter only accepts single email address or grant ID. Check out the [Shared folders](/docs/provider-guides/microsoft/shared-folders) guide for more information. (optional)
    starred = True # bool | When `true`, Nylas returns starred messages.  EWS only supports starred messages on Microsoft Exchange 2010 or later. (optional)
    subject = 'subject_example' # str | Return messages with a matching subject. This filter is case-sensitive and returns partial matches. (optional)
    thread_id = 'thread_id_example' # str | Return messages in the specified thread. (optional)
    to = 'to_example' # str | Return messages sent to the specified email address.  For Microsoft grants, Nylas sometimes doesn't return messages that satisfy the conditions of this query parameter. This is because of a limitation on the provider. Instead, you can use the `thread_id` to retrieve a specific conversation. (optional)
    unread = True # bool | When `true`, Nylas returns unread messages. (optional)

    try:
        # Return all Messages
        api_response = await api_instance.get_messages(grant_id, any_email=any_email, bcc=bcc, cc=cc, fields=fields, var_from=var_from, has_attachment=has_attachment, var_in=var_in, limit=limit, metadata_pair=metadata_pair, modified_after=modified_after, modified_before=modified_before, order_direction=order_direction, page_token=page_token, query_imap=query_imap, received_after=received_after, received_before=received_before, search_query_native=search_query_native, select=select, shared_from=shared_from, starred=starred, subject=subject, thread_id=thread_id, to=to, unread=unread)
        print("The response of MessagesApi->get_messages:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling MessagesApi->get_messages: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **grant_id** | **str**| ID of the grant to access. You can also use the email address associated with the grant, or use &#x60;/me/&#x60; to refer to the grant associated with an access token. | 
 **any_email** | **str**| Return messages that were sent to or received from this comma-separated list of email addresses (for example, &#x60;leyah@example.com,nyla@example.com&#x60;). Nylas returns messages that contain one of the specified email addresses in the To, From, CC, or BCC fields. You can specify up to 25 email addresses per request. | [optional] 
 **bcc** | **str**| Return messages that include the specified email address in the BCC list. Because most SMTP gateways remove BCC information, Nylas usually returns messages sent from the current grant.  For Microsoft grants, Nylas sometimes doesn&#39;t return messages that satisfy the conditions of this query parameter. This is because of a limitation on the provider. Instead, you can use the &#x60;thread_id&#x60; to retrieve a specific conversation. | [optional] 
 **cc** | **str**| Return messages that include the specified email address in the CC list.  For Microsoft grants, Nylas sometimes doesn&#39;t return messages that satisfy the conditions of this query parameter. This is because of a limitation on the provider. Instead, you can use the &#x60;thread_id&#x60; to retrieve a specific conversation. | [optional] 
 **fields** | **str**| Return the specified data for each message.  - &#x60;standard&#x60;: Returns the standard message payload. - &#x60;include_headers&#x60;: Returns messages and their full set of headers. - &#x60;include_basic_headers&#x60;: Returns messages with only the three RFC threading headers   (&#x60;Message-ID&#x60;, &#x60;In-Reply-To&#x60;, &#x60;References&#x60;) in the &#x60;headers&#x60; array. Use this option when you   only need to track message identity and thread relationships — payload size is significantly   smaller than &#x60;include_headers&#x60;. - &#x60;include_tracking_options&#x60;: Returns messages and their [tracking settings](/docs/v3/email/message-tracking/). - &#x60;include_junk_reason&#x60;: (Agent Accounts only) Returns messages with the &#x60;junk_reason&#x60; object on   messages in the Junk folder. - &#x60;raw_mime&#x60;: Returns the &#x60;grant_id&#x60;, &#x60;object&#x60;, &#x60;id&#x60;, and &#x60;raw_mime&#x60; fields for each message. | [optional] [default to &#39;standard&#39;]
 **var_from** | **str**| Return messages sent from the specified email address. If you want to filter for messages sent from the current grant, use the &#x60;in&#x60; query parameter and specify the Sent folder instead.  For Microsoft grants, Nylas sometimes doesn&#39;t return messages that satisfy the conditions of this query parameter. This is because of a limitation on the provider. Instead, you can use the &#x60;thread_id&#x60; to retrieve a specific conversation. | [optional] 
 **has_attachment** | **bool**| When &#x60;true&#x60;, Nylas returns messages that include attachments. | [optional] 
 **var_in** | **str**| Return messages in the specified folder or label, by folder ID. Required when using &#x60;shared_from&#x60; or &#x60;query_imap&#x60;. | [optional] 
 **limit** | **int**| The maximum number of objects to return. See [Pagination](/docs/reference/api/#pagination) for more information. | [optional] [default to 50]
 **metadata_pair** | **str**| Pass one indexed metadata key/value pair (for example, &#x60;?metadata_pair&#x3D;key1:value&#x60;) to search for objects. The key must be &#x60;key1&#x60;, &#x60;key2&#x60;, &#x60;key3&#x60;, &#x60;key4&#x60;, or &#x60;key5&#x60;. See [Metadata](/docs/reference/api/#metadata) for more information. | [optional] 
 **modified_after** | **int**| (EWS only) Return messages modified after the specified time, in seconds using the Unix timestamp format. | [optional] 
 **modified_before** | **int**| (EWS only) Return messages modified before the specified time, in seconds using the Unix timestamp format. | [optional] 
 **order_direction** | **str**| Use with &#x60;metadata_pair&#x60; only. Orders the results by when metadata was first set on each message. &#x60;asc&#x60; returns the oldest first and &#x60;desc&#x60; returns the newest first. Pass the same value with &#x60;page_token&#x60; on every page. | [optional] [default to &#39;asc&#39;]
 **page_token** | **str**| An identifier that specifies which page of data to return. You can get this value from the &#x60;next_cursor&#x60; response field. See [Pagination](/docs/reference/api/#pagination) for more information. | [optional] 
 **query_imap** | **bool**| (IMAP, Yahoo, and iCloud only) When &#x60;true&#x60;, Nylas queries the IMAP server directly instead of the Nylas database. You also need to set the &#x60;in&#x60; query parameter in your request so Nylas knows which folder to query. | [optional] [default to False]
 **received_after** | **int**| Return messages received after the specified time, in seconds using the Unix timestamp format. | [optional] 
 **received_before** | **int**| Return messages received before the specified time, in seconds using the Unix timestamp format. | [optional] 
 **search_query_native** | **str**| Specify a URL-encoded search query. Connected providers use their provider-specific syntax, while Nylas Agent Accounts use Nylas full-text search syntax. The query parameters that you can use alongside &#x60;search_query_native&#x60; depend on the provider:  - **Google**: &#x60;in&#x60;, &#x60;limit&#x60;, and &#x60;page_token&#x60; - **Microsoft**: &#x60;in&#x60;, &#x60;limit&#x60;, and &#x60;page_token&#x60; - **IMAP/Yahoo/iCloud**: Any parameter - **EWS**: Any parameter _except_ &#x60;thread_id&#x60; - **Nylas Agent Accounts**: Any other parameter supported for Agent Accounts by this endpoint  For an overview of searching messages and threads with &#x60;search_query_native&#x60; across providers, see [Searching with Nylas](/docs/dev-guide/best-practices/search/#search-messages-and-threads-using-search_query_native). If you&#39;re using a Nylas Agent Account, see [Email search for Agent Accounts](/docs/v3/agent-accounts/email-search/) for the complete Nylas search syntax, examples, and limits. | [optional] 
 **select** | **str**| Specify fields that you want Nylas to return, as a comma-separated list (for example, &#x60;select&#x3D;id,updated_at&#x60;). This allows you to receive only the portion of object data that you&#39;re interested in. You can use &#x60;select&#x60; to optimize response size and reduce latency by limiting queries to only the information that you need. | [optional] 
 **shared_from** | **str**| (Microsoft only) When provided, Nylas returns items that were shared from the specified email address. It also accepts grant ID. This parameter only accepts single email address or grant ID. Check out the [Shared folders](/docs/provider-guides/microsoft/shared-folders) guide for more information. | [optional] 
 **starred** | **bool**| When &#x60;true&#x60;, Nylas returns starred messages.  EWS only supports starred messages on Microsoft Exchange 2010 or later. | [optional] 
 **subject** | **str**| Return messages with a matching subject. This filter is case-sensitive and returns partial matches. | [optional] 
 **thread_id** | **str**| Return messages in the specified thread. | [optional] 
 **to** | **str**| Return messages sent to the specified email address.  For Microsoft grants, Nylas sometimes doesn&#39;t return messages that satisfy the conditions of this query parameter. This is because of a limitation on the provider. Instead, you can use the &#x60;thread_id&#x60; to retrieve a specific conversation. | [optional] 
 **unread** | **bool**| When &#x60;true&#x60;, Nylas returns unread messages. | [optional] 

### Return type

[**InlineObject31**](InlineObject31.md)

### Authorization

[ACCESS_TOKEN](../README.md#ACCESS_TOKEN), [NYLAS_API_KEY](../README.md#NYLAS_API_KEY)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | Messages response |  -  |
**400** | Bad Request |  -  |
**401** | Unauthorized |  -  |
**403** | Forbidden |  -  |
**404** | Not Found |  -  |
**429** | Rate limited. The provider or Nylas throttled the request. If a provider throttles a request and says how long to wait, the &#x60;Retry-After&#x60; header gives that number of seconds. When the header is missing, retry with exponential backoff. See [429 rate limit errors by provider](/docs/api/errors/400-response/#429-rate-limit-errors-by-provider). |  * Retry-After - The number of seconds to wait before retrying, rounded up. Present only when the provider, or Nylas for an Agent Account send, said how long to wait. <br>  |
**504** | Provider Failure |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **get_messages_id**
> InlineObject32 get_messages_id(grant_id, message_id, fields=fields, select=select, query_imap=query_imap, shared_from=shared_from)

**Synchronous variant:** `get_messages_id_sync(...)` — same parameters and return type, but blocks until completion instead of requiring `await`.

Return a Message

Returns the specified message.

### Example

* Bearer (NYLAS_ACCESS_TOKEN) Authentication (ACCESS_TOKEN):
* Bearer (NYLAS_API_KEY) Authentication (NYLAS_API_KEY):

```python
import nylas_python_sdk
from nylas_python_sdk.models.inline_object32 import InlineObject32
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
    api_instance = nylas_python_sdk.MessagesApi(api_client)
    grant_id = 'nyla@example.com' # str | ID of the grant to access. You can also use the email address associated with the grant, or use `/me/` to refer to the grant associated with an access token.
    message_id = 'message_id_example' # str | ID of the message to access. We recommend you URL-encode this field, or you might receive a [`404` error](/docs/api/errors/400-response/) if the ID contains special characters (for example, `#`).
    fields = 'standard' # str | Return the specified data for each message.   - `standard`: Returns the standard message payload.  - `include_headers`: Returns the message and its full set of headers.  - `include_basic_headers`: Returns the message with only the three RFC threading headers    (`Message-ID`, `In-Reply-To`, `References`) in the `headers` array. Use this option when you    only need to track message identity and thread relationships — payload size is significantly    smaller than `include_headers`.  - `include_tracking_options`: Returns the message and its [tracking settings](/docs/v3/email/message-tracking/).  - `include_junk_reason`: (Agent Accounts only) Returns the message with the `junk_reason` object    if the message is in the Junk folder.  - `raw_mime`: Returns the `grant_id`, `object`, `id`, and `raw_mime` fields for the message. (optional) (default to 'standard')
    select = 'select_example' # str | Specify fields that you want Nylas to return, as a comma-separated list (for example, `select=id,updated_at`). This allows you to receive only the portion of object data that you're interested in. You can use `select` to optimize response size and reduce latency by limiting queries to only the information that you need. (optional)
    query_imap = False # bool | (IMAP, iCloud, and Yahoo only) When `true`, Nylas queries from the IMAP server directly instead of the Nylas database. (optional) (default to False)
    shared_from = 'shared_from_example' # str | (Microsoft only) When provided, Nylas returns items that were shared from the specified email address. It also accepts grant ID. This parameter only accepts single email address or grant ID. Check out the [Shared folders](/docs/provider-guides/microsoft/shared-folders) guide for more information. (optional)

    try:
        # Return a Message
        api_response = await api_instance.get_messages_id(grant_id, message_id, fields=fields, select=select, query_imap=query_imap, shared_from=shared_from)
        print("The response of MessagesApi->get_messages_id:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling MessagesApi->get_messages_id: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **grant_id** | **str**| ID of the grant to access. You can also use the email address associated with the grant, or use &#x60;/me/&#x60; to refer to the grant associated with an access token. | 
 **message_id** | **str**| ID of the message to access. We recommend you URL-encode this field, or you might receive a [&#x60;404&#x60; error](/docs/api/errors/400-response/) if the ID contains special characters (for example, &#x60;#&#x60;). | 
 **fields** | **str**| Return the specified data for each message.   - &#x60;standard&#x60;: Returns the standard message payload.  - &#x60;include_headers&#x60;: Returns the message and its full set of headers.  - &#x60;include_basic_headers&#x60;: Returns the message with only the three RFC threading headers    (&#x60;Message-ID&#x60;, &#x60;In-Reply-To&#x60;, &#x60;References&#x60;) in the &#x60;headers&#x60; array. Use this option when you    only need to track message identity and thread relationships — payload size is significantly    smaller than &#x60;include_headers&#x60;.  - &#x60;include_tracking_options&#x60;: Returns the message and its [tracking settings](/docs/v3/email/message-tracking/).  - &#x60;include_junk_reason&#x60;: (Agent Accounts only) Returns the message with the &#x60;junk_reason&#x60; object    if the message is in the Junk folder.  - &#x60;raw_mime&#x60;: Returns the &#x60;grant_id&#x60;, &#x60;object&#x60;, &#x60;id&#x60;, and &#x60;raw_mime&#x60; fields for the message. | [optional] [default to &#39;standard&#39;]
 **select** | **str**| Specify fields that you want Nylas to return, as a comma-separated list (for example, &#x60;select&#x3D;id,updated_at&#x60;). This allows you to receive only the portion of object data that you&#39;re interested in. You can use &#x60;select&#x60; to optimize response size and reduce latency by limiting queries to only the information that you need. | [optional] 
 **query_imap** | **bool**| (IMAP, iCloud, and Yahoo only) When &#x60;true&#x60;, Nylas queries from the IMAP server directly instead of the Nylas database. | [optional] [default to False]
 **shared_from** | **str**| (Microsoft only) When provided, Nylas returns items that were shared from the specified email address. It also accepts grant ID. This parameter only accepts single email address or grant ID. Check out the [Shared folders](/docs/provider-guides/microsoft/shared-folders) guide for more information. | [optional] 

### Return type

[**InlineObject32**](InlineObject32.md)

### Authorization

[ACCESS_TOKEN](../README.md#ACCESS_TOKEN), [NYLAS_API_KEY](../README.md#NYLAS_API_KEY)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | Message response |  -  |
**400** | Bad Request |  -  |
**401** | Unauthorized |  -  |
**403** | Forbidden |  -  |
**404** | Not Found |  -  |
**429** | Rate limited. The provider or Nylas throttled the request. If a provider throttles a request and says how long to wait, the &#x60;Retry-After&#x60; header gives that number of seconds. When the header is missing, retry with exponential backoff. See [429 rate limit errors by provider](/docs/api/errors/400-response/#429-rate-limit-errors-by-provider). |  * Retry-After - The number of seconds to wait before retrying, rounded up. Present only when the provider, or Nylas for an Agent Account send, said how long to wait. <br>  |
**504** | Provider Failure |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **get_schedule_by_id**
> InlineObject35 get_schedule_by_id(schedule_id, grant_id)

**Synchronous variant:** `get_schedule_by_id_sync(...)` — same parameters and return type, but blocks until completion instead of requiring `await`.

Return a scheduled message

Returns the specified scheduled message. You can retrieve both sent and unsent messages.

### Example

* Bearer (NYLAS_ACCESS_TOKEN) Authentication (ACCESS_TOKEN):
* Bearer (NYLAS_API_KEY) Authentication (NYLAS_API_KEY):

```python
import nylas_python_sdk
from nylas_python_sdk.models.inline_object35 import InlineObject35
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
    api_instance = nylas_python_sdk.MessagesApi(api_client)
    schedule_id = 'schedule_id_example' # str | The ID of the scheduled message that you want to retrieve.
    grant_id = 'grant_id_example' # str | ID of the grant to access. Use `/me/` to refer to the grant associated with an access token.

    try:
        # Return a scheduled message
        api_response = await api_instance.get_schedule_by_id(schedule_id, grant_id)
        print("The response of MessagesApi->get_schedule_by_id:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling MessagesApi->get_schedule_by_id: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **schedule_id** | **str**| The ID of the scheduled message that you want to retrieve. | 
 **grant_id** | **str**| ID of the grant to access. Use &#x60;/me/&#x60; to refer to the grant associated with an access token. | 

### Return type

[**InlineObject35**](InlineObject35.md)

### Authorization

[ACCESS_TOKEN](../README.md#ACCESS_TOKEN), [NYLAS_API_KEY](../README.md#NYLAS_API_KEY)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | Schedule Retrieved |  -  |
**401** | Unauthorized |  -  |
**403** | Forbidden |  -  |
**404** | Not Found |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **get_schedules**
> InlineObject34 get_schedules(grant_id)

**Synchronous variant:** `get_schedules_sync(...)` — same parameters and return type, but blocks until completion instead of requiring `await`.

Return scheduled messages

Returns a list of scheduled messages. You can retrieve both sent and unsent messages.

### Example

* Bearer (NYLAS_ACCESS_TOKEN) Authentication (ACCESS_TOKEN):
* Bearer (NYLAS_API_KEY) Authentication (NYLAS_API_KEY):

```python
import nylas_python_sdk
from nylas_python_sdk.models.inline_object34 import InlineObject34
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
    api_instance = nylas_python_sdk.MessagesApi(api_client)
    grant_id = 'grant_id_example' # str | ID of the grant to access. Use `/me/` to refer to the grant associated with an access token.

    try:
        # Return scheduled messages
        api_response = await api_instance.get_schedules(grant_id)
        print("The response of MessagesApi->get_schedules:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling MessagesApi->get_schedules: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **grant_id** | **str**| ID of the grant to access. Use &#x60;/me/&#x60; to refer to the grant associated with an access token. | 

### Return type

[**InlineObject34**](InlineObject34.md)

### Authorization

[ACCESS_TOKEN](../README.md#ACCESS_TOKEN), [NYLAS_API_KEY](../README.md#NYLAS_API_KEY)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | Schedule(s) Successfully Retrieved |  -  |
**400** | Bad Request |  -  |
**401** | Unauthorized |  -  |
**403** | Forbidden |  -  |
**429** | Rate limited. The provider or Nylas throttled the request. If a provider throttles a request and says how long to wait, the &#x60;Retry-After&#x60; header gives that number of seconds. When the header is missing, retry with exponential backoff. See [429 rate limit errors by provider](/docs/api/errors/400-response/#429-rate-limit-errors-by-provider). |  * Retry-After - The number of seconds to wait before retrying, rounded up. Present only when the provider, or Nylas for an Agent Account send, said how long to wait. <br>  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **put_messages_id**
> InlineObject32 put_messages_id(grant_id, message_id, select=select, query_imap=query_imap, shared_from=shared_from, message_update_payload=message_update_payload)

**Synchronous variant:** `put_messages_id_sync(...)` — same parameters and return type, but blocks until completion instead of requiring `await`.

Update message attributes

Updates the attributes (folders, stars, read/unread status, and so on) for the specified email
message.

When you make a `PUT` request, Nylas replaces all data in the nested object with the information
included in your request. For more information, see
[Updating objects](/docs/reference/api/#updating-objects).

### Example

* Bearer (NYLAS_ACCESS_TOKEN) Authentication (ACCESS_TOKEN):
* Bearer (NYLAS_API_KEY) Authentication (NYLAS_API_KEY):

```python
import nylas_python_sdk
from nylas_python_sdk.models.inline_object32 import InlineObject32
from nylas_python_sdk.models.message_update_payload import MessageUpdatePayload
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
    api_instance = nylas_python_sdk.MessagesApi(api_client)
    grant_id = 'nyla@example.com' # str | ID of the grant to access. You can also use the email address associated with the grant, or use `/me/` to refer to the grant associated with an access token.
    message_id = 'message_id_example' # str | ID of the message to access. We recommend you URL-encode this field, or you might receive a [`404` error](/docs/api/errors/400-response/) if the ID contains special characters (for example, `#`).
    select = 'select_example' # str | Specify fields that you want Nylas to return, as a comma-separated list (for example, `select=id,updated_at`). This allows you to receive only the portion of object data that you're interested in. You can use `select` to optimize response size and reduce latency by limiting queries to only the information that you need. (optional)
    query_imap = False # bool | (IMAP, iCloud, and Yahoo only) When `true`, Nylas queries from the IMAP server directly instead of the Nylas database. (optional) (default to False)
    shared_from = 'shared_from_example' # str | (Microsoft only) When provided, Nylas returns items that were shared from the specified email address. It also accepts grant ID. This parameter only accepts single email address or grant ID. Check out the [Shared folders](/docs/provider-guides/microsoft/shared-folders) guide for more information. (optional)
    message_update_payload = nylas_python_sdk.MessageUpdatePayload() # MessageUpdatePayload |  (optional)

    try:
        # Update message attributes
        api_response = await api_instance.put_messages_id(grant_id, message_id, select=select, query_imap=query_imap, shared_from=shared_from, message_update_payload=message_update_payload)
        print("The response of MessagesApi->put_messages_id:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling MessagesApi->put_messages_id: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **grant_id** | **str**| ID of the grant to access. You can also use the email address associated with the grant, or use &#x60;/me/&#x60; to refer to the grant associated with an access token. | 
 **message_id** | **str**| ID of the message to access. We recommend you URL-encode this field, or you might receive a [&#x60;404&#x60; error](/docs/api/errors/400-response/) if the ID contains special characters (for example, &#x60;#&#x60;). | 
 **select** | **str**| Specify fields that you want Nylas to return, as a comma-separated list (for example, &#x60;select&#x3D;id,updated_at&#x60;). This allows you to receive only the portion of object data that you&#39;re interested in. You can use &#x60;select&#x60; to optimize response size and reduce latency by limiting queries to only the information that you need. | [optional] 
 **query_imap** | **bool**| (IMAP, iCloud, and Yahoo only) When &#x60;true&#x60;, Nylas queries from the IMAP server directly instead of the Nylas database. | [optional] [default to False]
 **shared_from** | **str**| (Microsoft only) When provided, Nylas returns items that were shared from the specified email address. It also accepts grant ID. This parameter only accepts single email address or grant ID. Check out the [Shared folders](/docs/provider-guides/microsoft/shared-folders) guide for more information. | [optional] 
 **message_update_payload** | [**MessageUpdatePayload**](MessageUpdatePayload.md)|  | [optional] 

### Return type

[**InlineObject32**](InlineObject32.md)

### Authorization

[ACCESS_TOKEN](../README.md#ACCESS_TOKEN), [NYLAS_API_KEY](../README.md#NYLAS_API_KEY)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | Message response |  -  |
**400** | Bad Request |  -  |
**401** | Unauthorized |  -  |
**403** | Forbidden |  -  |
**404** | Not Found |  -  |
**429** | Rate limited. The provider or Nylas throttled the request. If a provider throttles a request and says how long to wait, the &#x60;Retry-After&#x60; header gives that number of seconds. When the header is missing, retry with exponential backoff. See [429 rate limit errors by provider](/docs/api/errors/400-response/#429-rate-limit-errors-by-provider). |  * Retry-After - The number of seconds to wait before retrying, rounded up. Present only when the provider, or Nylas for an Agent Account send, said how long to wait. <br>  |
**504** | Provider Failure |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **send_message**
> InlineObject send_message(grant_id, fields=fields, idempotency_key=idempotency_key, send_message_request=send_message_request)

**Synchronous variant:** `send_message_sync(...)` — same parameters and return type, but blocks until completion instead of requiring `await`.

Send a Message

Sends the specified message. If you want to send the message immediately, omit the `send_at` field
from your request. If you want to schedule it to be sent later, set `send_at` to the time you want
to send the message, in seconds using the Unix timestamp format.

For more information about scheduling messages, see
[Schedule messages to send in the future](/docs/v3/email/scheduled-send/).

To use a custom hostname for link click or message open tracking, provide
`tracking_options.domain_name`. Nylas validates that the authenticated organization owns an
active certificate for the hostname. If you omit the field, Nylas uses its regional tracking
hostname. Scheduled sends validate an explicit custom hostname when you create the schedule and
revalidate it immediately before delivery. If the hostname is no longer eligible, the scheduled
send fails without falling back to a Nylas hostname.

(Google and Microsoft Graph only) When scheduling a message, you can set `use_draft` to `true` to
save the message in the user's Drafts folder until it's sent.

Nylas also supports sending raw MIME messages. For more information, see [Send messages with MIME data](/docs/v3/email/headers-mime-data/#send-messages-with-mime-data).

### Queued sends on Agent Accounts

When an Agent Account sends faster than its
[per-second rate limit](/docs/v3/agent-accounts/send-limits/#per-second-send-rate-limit), Nylas
can queue the message instead of rejecting it, and returns `202 Accepted` with the same message
object. Queued messages are sent in order, usually within seconds. A message at the back of a
full queue can take up to 90 seconds. A queued response never includes the
`headers` array, so `fields=include_headers` and `fields=include_basic_headers` have no effect on
it. Subscribe to `message.delivered` to confirm that a queued message went out, and to
`message.send_failed` to learn if it couldn't be sent. See
[Send queueing](/docs/v3/agent-accounts/send-limits/#send-queueing).

### Limitations

Microsoft Graph and iCloud don't support the `List-Unsubscribe-Post` or `List-Unsubscribe` headers.

### Example

* Bearer (NYLAS_ACCESS_TOKEN) Authentication (ACCESS_TOKEN):
* Bearer (NYLAS_API_KEY) Authentication (NYLAS_API_KEY):

```python
import nylas_python_sdk
from nylas_python_sdk.models.inline_object import InlineObject
from nylas_python_sdk.models.send_message_request import SendMessageRequest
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
    api_instance = nylas_python_sdk.MessagesApi(api_client)
    grant_id = 'nyla@example.com' # str | ID of the grant to access. You can also use the email address associated with the grant, or use `/me/` to refer to the grant associated with an access token.
    fields = 'fields_example' # str | Include message headers in the send response. Headers are returned in the same `headers` array format as [Get Message](/docs/reference/api/messages/get-messages-id/) responses. If you omit `fields`, Nylas returns the standard send response without a `headers` array.  - `include_headers`: Returns the full set of headers on the response. - `include_basic_headers`: Returns only the three RFC threading headers (`Message-ID`,   `In-Reply-To`, `References`). Use this option when you only need to track message identity   and thread relationships — payload size is significantly smaller than `include_headers`.  Supported on **synchronous** send only. You can't use `fields` with `send_at`: a scheduled send request that includes `fields` returns a `400` error. The parameter has no effect when an Agent Account send is [queued](/docs/v3/agent-accounts/send-limits/#send-queueing) and returns `202`.  For provider support details, see [Using email headers and MIME data](/docs/v3/email/headers-mime-data/#provider-support). (optional)
    idempotency_key = 'f47ac10b-58cc-4372-a567-0e02b2c3d479' # str | A unique, client-generated key (max 256 characters) that lets you safely retry this send request without sending duplicate emails. Nylas caches the response (success or error) for 1 hour, scoped per grant. A retry with the same key and payload returns the cached response with the `Idempotent-Response: true` header set. See [Idempotent send requests](/docs/v3/email/idempotent-send/) for the full retry behavior and error responses. (optional)
    send_message_request = nylas_python_sdk.SendMessageRequest() # SendMessageRequest |  (optional)

    try:
        # Send a Message
        api_response = await api_instance.send_message(grant_id, fields=fields, idempotency_key=idempotency_key, send_message_request=send_message_request)
        print("The response of MessagesApi->send_message:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling MessagesApi->send_message: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **grant_id** | **str**| ID of the grant to access. You can also use the email address associated with the grant, or use &#x60;/me/&#x60; to refer to the grant associated with an access token. | 
 **fields** | **str**| Include message headers in the send response. Headers are returned in the same &#x60;headers&#x60; array format as [Get Message](/docs/reference/api/messages/get-messages-id/) responses. If you omit &#x60;fields&#x60;, Nylas returns the standard send response without a &#x60;headers&#x60; array.  - &#x60;include_headers&#x60;: Returns the full set of headers on the response. - &#x60;include_basic_headers&#x60;: Returns only the three RFC threading headers (&#x60;Message-ID&#x60;,   &#x60;In-Reply-To&#x60;, &#x60;References&#x60;). Use this option when you only need to track message identity   and thread relationships — payload size is significantly smaller than &#x60;include_headers&#x60;.  Supported on **synchronous** send only. You can&#39;t use &#x60;fields&#x60; with &#x60;send_at&#x60;: a scheduled send request that includes &#x60;fields&#x60; returns a &#x60;400&#x60; error. The parameter has no effect when an Agent Account send is [queued](/docs/v3/agent-accounts/send-limits/#send-queueing) and returns &#x60;202&#x60;.  For provider support details, see [Using email headers and MIME data](/docs/v3/email/headers-mime-data/#provider-support). | [optional] 
 **idempotency_key** | **str**| A unique, client-generated key (max 256 characters) that lets you safely retry this send request without sending duplicate emails. Nylas caches the response (success or error) for 1 hour, scoped per grant. A retry with the same key and payload returns the cached response with the &#x60;Idempotent-Response: true&#x60; header set. See [Idempotent send requests](/docs/v3/email/idempotent-send/) for the full retry behavior and error responses. | [optional] 
 **send_message_request** | [**SendMessageRequest**](SendMessageRequest.md)|  | [optional] 

### Return type

[**InlineObject**](InlineObject.md)

### Authorization

[ACCESS_TOKEN](../README.md#ACCESS_TOKEN), [NYLAS_API_KEY](../README.md#NYLAS_API_KEY)

### HTTP request headers

 - **Content-Type**: application/json, multipart/form-data
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | Message sent. Nylas returns &#x60;200&#x60; for an immediate send. A scheduled send (with &#x60;send_at&#x60;) returns &#x60;202&#x60; for standard grants and &#x60;200&#x60; for Agent Account grants. |  -  |
**202** | Send accepted. Nylas returns &#x60;202&#x60; when the request includes &#x60;send_at&#x60; for a standard grant. Agent Account grants return &#x60;200&#x60; for scheduled sends, and their response doesn&#39;t echo &#x60;send_at&#x60; or &#x60;use_draft&#x60;. An Agent Account also returns &#x60;202&#x60; when it sends faster than its per-second rate limit and Nylas queues the message to send shortly after. A queued response has the same message object as a &#x60;200&#x60;, without the &#x60;headers&#x60; array. See [Send queueing](/docs/v3/agent-accounts/send-limits/#send-queueing). |  -  |
**400** | Bad Request |  -  |
**401** | Unauthorized |  -  |
**403** | Forbidden |  -  |
**404** | Not Found |  -  |
**409** | Conflict. Returned when an &#x60;Idempotency-Key&#x60; conflicts with an existing entry. |  -  |
**429** | Rate limited. The provider or Nylas throttled the request. If a provider throttles a request and says how long to wait, the &#x60;Retry-After&#x60; header gives that number of seconds. When the header is missing, retry with exponential backoff. See [429 rate limit errors by provider](/docs/api/errors/400-response/#429-rate-limit-errors-by-provider). |  * Retry-After - The number of seconds to wait before retrying, rounded up. Present only when the provider, or Nylas for an Agent Account send, said how long to wait. <br>  |
**504** | Provider Failure |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

