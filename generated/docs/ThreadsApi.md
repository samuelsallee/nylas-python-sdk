# nylas_python_sdk.ThreadsApi

All URIs are relative to *https://api.us.nylas.com*

Method | HTTP request | Description
------------- | ------------- | -------------
[**delete_threads_id**](ThreadsApi.md#delete_threads_id) | **DELETE** /v3/grants/{grant_id}/threads/{thread_id} | Delete a thread
[**get_threads**](ThreadsApi.md#get_threads) | **GET** /v3/grants/{grant_id}/threads | Return all threads
[**get_threads_id**](ThreadsApi.md#get_threads_id) | **GET** /v3/grants/{grant_id}/threads/{thread_id} | Return a thread
[**put_threads_id**](ThreadsApi.md#put_threads_id) | **PUT** /v3/grants/{grant_id}/threads/{thread_id} | Update a thread


# **delete_threads_id**
> DeleteBookingsId200Response delete_threads_id(grant_id, thread_id, shared_folder_id=shared_folder_id, shared_from=shared_from)

**Synchronous variant:** `delete_threads_id_sync(...)` — same parameters and return type, but blocks until completion instead of requiring `await`.

Delete a thread

Moves the specified thread to the Trash, including all messages in the thread.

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
    api_instance = nylas_python_sdk.ThreadsApi(api_client)
    grant_id = 'grant_id_example' # str | ID of the grant to access. Use `/me/` to refer to the grant associated with an access token.
    thread_id = 'thread_id_example' # str | ID of the thread to access. Nylas recommends you URL-encode this field, or you might receive a [`404` error](/docs/api/errors/400-response/) if the ID contains special characters (for example, `#`).
    shared_folder_id = 'shared_folder_id_example' # str | (Microsoft only) When provided, Nylas returns items from the specified shared folder ID. Required when using `shared_from`. This parameter only accepts a single folder ID. Check out the [Shared folders](/docs/provider-guides/microsoft/shared-folders) guide for more information. (optional)
    shared_from = 'shared_from_example' # str | (Microsoft only) When provided, Nylas returns items that were shared from the specified email address. It also accepts grant ID. This parameter only accepts single email address or grant ID. Check out the [Shared folders](/docs/provider-guides/microsoft/shared-folders) guide for more information. (optional)

    try:
        # Delete a thread
        api_response = await api_instance.delete_threads_id(grant_id, thread_id, shared_folder_id=shared_folder_id, shared_from=shared_from)
        print("The response of ThreadsApi->delete_threads_id:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling ThreadsApi->delete_threads_id: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **grant_id** | **str**| ID of the grant to access. Use &#x60;/me/&#x60; to refer to the grant associated with an access token. | 
 **thread_id** | **str**| ID of the thread to access. Nylas recommends you URL-encode this field, or you might receive a [&#x60;404&#x60; error](/docs/api/errors/400-response/) if the ID contains special characters (for example, &#x60;#&#x60;). | 
 **shared_folder_id** | **str**| (Microsoft only) When provided, Nylas returns items from the specified shared folder ID. Required when using &#x60;shared_from&#x60;. This parameter only accepts a single folder ID. Check out the [Shared folders](/docs/provider-guides/microsoft/shared-folders) guide for more information. | [optional] 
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

# **get_threads**
> InlineObject44 get_threads(grant_id, any_email=any_email, bcc=bcc, cc=cc, var_from=var_from, has_attachment=has_attachment, var_in=var_in, earliest_message_date=earliest_message_date, latest_message_after=latest_message_after, latest_message_before=latest_message_before, limit=limit, page_token=page_token, search_query_native=search_query_native, select=select, shared_from=shared_from, starred=starred, subject=subject, to=to, unread=unread)

**Synchronous variant:** `get_threads_sync(...)` — same parameters and return type, but blocks until completion instead of requiring `await`.

Return all threads

Returns all threads.

For Microsoft, IMAP, iCloud, Yahoo, and EWS, threads are ordered reverse chronologically by the latest message received.

For Google, thread ordering is not guaranteed to be reverse chronological due to a Gmail API limitation.
However, setting the `in` query parameter improves the likelihood of reverse chronological ordering significantly (approximately 40%).
While reverse chronological ordering remains unguaranteed even with the `in` parameter, we recommend using it to increase the chance of this ordering pattern.

<div id="admonition-warning">
⚠️ <b>Your users might receive a large number of threaded messages</b>. If you encounter
<a href="/docs/api/errors/400-response/"><code>429</code> errors</a> or provider
<a href="/docs/dev-guide/platform/rate-limits/">rate limits</a> when listing all threads, Nylas
recommends you set the <code>limit</code> parameter to 20 and add
<a href="#query-parameters">query parameters</a> to your request to
limit the results.</div>

### Example

* Bearer (NYLAS_ACCESS_TOKEN) Authentication (ACCESS_TOKEN):
* Bearer (NYLAS_API_KEY) Authentication (NYLAS_API_KEY):

```python
import nylas_python_sdk
from nylas_python_sdk.models.inline_object44 import InlineObject44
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
    api_instance = nylas_python_sdk.ThreadsApi(api_client)
    grant_id = 'nyla@example.com' # str | ID of the grant to access. You can also use the email address associated with the grant, or use `/me/` to refer to the grant associated with an access token.
    any_email = 'mail1@example.com,mail2@example.com' # str | Filter for threads that contain messages sent to or received from the email addresses in the comma-separated list. You may specify a maximum of 25 email addresses per query. (optional)
    bcc = 'bcc_example' # str | Filter for threads that contain messages BCC'd to the specified email address. Because most SMTP gateways remove BCC information from sent messages, any messages that Nylas returns are likely sent from the parent account.  For Microsoft grants, Nylas sometimes doesn't return messages that satisfy the conditions of this query parameter. This is because of a limitation on the provider. Instead, you can use the `thread_id` to retrieve a specific conversation. (optional)
    cc = 'cc_example' # str | Filter for threads that contain messages CC'd to the specified email address.  For Microsoft grants, Nylas sometimes doesn't return messages that satisfy the conditions of this query parameter. This is because of a limitation on the provider. Instead, you can use the `thread_id` to retrieve a specific conversation. (optional)
    var_from = 'var_from_example' # str | Filter for threads that include messages sent from the specified email address. If you want to filter for threads that include messages sent from the current grant, use the `in` query parameter and specify the Sent folder instead.  For Microsoft grants, Nylas sometimes doesn't return messages that satisfy the conditions of this query parameter. This is because of a limitation on the provider. Instead, you can use the `thread_id` to retrieve a specific conversation. (optional)
    has_attachment = False # bool | When `true`, filters for threads that include attachments. (optional) (default to False)
    var_in = 'var_in_example' # str | Return messages in the specified folder or label, by folder ID. Required when using `shared_from`. (optional)
    earliest_message_date = 56 # int | (Agent Accounts only) Filter for threads whose earliest message was sent or received at or after the specified time, in Unix timestamp format. Other providers return a `400` error. (optional)
    latest_message_after = 56 # int | Filter for threads whose most recent message was received after the specified time, in Unix timestamp format. (optional)
    latest_message_before = 56 # int | Filter for threads whose most recent message was received before the specified time, in Unix timestamp format. (optional)
    limit = 20 # int | The maximum number of objects to return. See [pagination](/docs/reference/api/#pagination) for more information. (optional) (default to 20)
    page_token = 'page_token_example' # str | An identifier that specifies which page of data to return. You can get this value from the `next_cursor` response field. See [Pagination](/docs/reference/api/#pagination) for more information. (optional)
    search_query_native = 'charger%20OR%20station' # str | Specify a URL-encoded search query. Connected providers use their provider-specific syntax, while Nylas Agent Accounts use Nylas full-text search syntax. The query parameters that you can use alongside `search_query_native` depend on the provider:  - **Google**: `in`, `limit`, and `page_token` - **Microsoft**: `in`, `limit`, and `page_token` - **IMAP/Yahoo/iCloud**: Any parameter - **EWS**: Any parameter _except_ `thread_id` - **Nylas Agent Accounts**: Any other parameter supported for Agent Accounts by this endpoint  For an overview of searching messages and threads with `search_query_native` across providers, see [Searching with Nylas](/docs/dev-guide/best-practices/search/#search-messages-and-threads-using-search_query_native). If you're using a Nylas Agent Account, see [Email search for Agent Accounts](/docs/v3/agent-accounts/email-search/) for the complete Nylas search syntax, examples, and limits. (optional)
    select = 'select_example' # str | Specify fields that you want Nylas to return, as a comma-separated list (for example, `select=id,updated_at`). This allows you to receive only the portion of object data that you're interested in. You can use `select` to optimize response size and reduce latency by limiting queries to only the information that you need. (optional)
    shared_from = 'shared_from_example' # str | (Microsoft only) When provided, Nylas returns items that were shared from the specified email address. It also accepts grant ID. This parameter only accepts single email address or grant ID. Check out the [Shared folders](/docs/provider-guides/microsoft/shared-folders) guide for more information. (optional)
    starred = True # bool | Filter for threads that contain one or more starred messages. (optional)
    subject = 'subject_example' # str | Return threads that contain messages with a matching subject. This filter is case-sensitive and returns partial matches. (optional)
    to = 'to_example' # str | Filter for threads that contain messages sent to the specified email address.  For Microsoft grants, Nylas sometimes doesn't return messages that satisfy the conditions of this query parameter. This is because of a limitation on the provider. Instead, you can use the `thread_id` to retrieve a specific conversation. (optional)
    unread = True # bool | Filter for threads that contain one or more unread messages. (optional)

    try:
        # Return all threads
        api_response = await api_instance.get_threads(grant_id, any_email=any_email, bcc=bcc, cc=cc, var_from=var_from, has_attachment=has_attachment, var_in=var_in, earliest_message_date=earliest_message_date, latest_message_after=latest_message_after, latest_message_before=latest_message_before, limit=limit, page_token=page_token, search_query_native=search_query_native, select=select, shared_from=shared_from, starred=starred, subject=subject, to=to, unread=unread)
        print("The response of ThreadsApi->get_threads:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling ThreadsApi->get_threads: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **grant_id** | **str**| ID of the grant to access. You can also use the email address associated with the grant, or use &#x60;/me/&#x60; to refer to the grant associated with an access token. | 
 **any_email** | **str**| Filter for threads that contain messages sent to or received from the email addresses in the comma-separated list. You may specify a maximum of 25 email addresses per query. | [optional] 
 **bcc** | **str**| Filter for threads that contain messages BCC&#39;d to the specified email address. Because most SMTP gateways remove BCC information from sent messages, any messages that Nylas returns are likely sent from the parent account.  For Microsoft grants, Nylas sometimes doesn&#39;t return messages that satisfy the conditions of this query parameter. This is because of a limitation on the provider. Instead, you can use the &#x60;thread_id&#x60; to retrieve a specific conversation. | [optional] 
 **cc** | **str**| Filter for threads that contain messages CC&#39;d to the specified email address.  For Microsoft grants, Nylas sometimes doesn&#39;t return messages that satisfy the conditions of this query parameter. This is because of a limitation on the provider. Instead, you can use the &#x60;thread_id&#x60; to retrieve a specific conversation. | [optional] 
 **var_from** | **str**| Filter for threads that include messages sent from the specified email address. If you want to filter for threads that include messages sent from the current grant, use the &#x60;in&#x60; query parameter and specify the Sent folder instead.  For Microsoft grants, Nylas sometimes doesn&#39;t return messages that satisfy the conditions of this query parameter. This is because of a limitation on the provider. Instead, you can use the &#x60;thread_id&#x60; to retrieve a specific conversation. | [optional] 
 **has_attachment** | **bool**| When &#x60;true&#x60;, filters for threads that include attachments. | [optional] [default to False]
 **var_in** | **str**| Return messages in the specified folder or label, by folder ID. Required when using &#x60;shared_from&#x60;. | [optional] 
 **earliest_message_date** | **int**| (Agent Accounts only) Filter for threads whose earliest message was sent or received at or after the specified time, in Unix timestamp format. Other providers return a &#x60;400&#x60; error. | [optional] 
 **latest_message_after** | **int**| Filter for threads whose most recent message was received after the specified time, in Unix timestamp format. | [optional] 
 **latest_message_before** | **int**| Filter for threads whose most recent message was received before the specified time, in Unix timestamp format. | [optional] 
 **limit** | **int**| The maximum number of objects to return. See [pagination](/docs/reference/api/#pagination) for more information. | [optional] [default to 20]
 **page_token** | **str**| An identifier that specifies which page of data to return. You can get this value from the &#x60;next_cursor&#x60; response field. See [Pagination](/docs/reference/api/#pagination) for more information. | [optional] 
 **search_query_native** | **str**| Specify a URL-encoded search query. Connected providers use their provider-specific syntax, while Nylas Agent Accounts use Nylas full-text search syntax. The query parameters that you can use alongside &#x60;search_query_native&#x60; depend on the provider:  - **Google**: &#x60;in&#x60;, &#x60;limit&#x60;, and &#x60;page_token&#x60; - **Microsoft**: &#x60;in&#x60;, &#x60;limit&#x60;, and &#x60;page_token&#x60; - **IMAP/Yahoo/iCloud**: Any parameter - **EWS**: Any parameter _except_ &#x60;thread_id&#x60; - **Nylas Agent Accounts**: Any other parameter supported for Agent Accounts by this endpoint  For an overview of searching messages and threads with &#x60;search_query_native&#x60; across providers, see [Searching with Nylas](/docs/dev-guide/best-practices/search/#search-messages-and-threads-using-search_query_native). If you&#39;re using a Nylas Agent Account, see [Email search for Agent Accounts](/docs/v3/agent-accounts/email-search/) for the complete Nylas search syntax, examples, and limits. | [optional] 
 **select** | **str**| Specify fields that you want Nylas to return, as a comma-separated list (for example, &#x60;select&#x3D;id,updated_at&#x60;). This allows you to receive only the portion of object data that you&#39;re interested in. You can use &#x60;select&#x60; to optimize response size and reduce latency by limiting queries to only the information that you need. | [optional] 
 **shared_from** | **str**| (Microsoft only) When provided, Nylas returns items that were shared from the specified email address. It also accepts grant ID. This parameter only accepts single email address or grant ID. Check out the [Shared folders](/docs/provider-guides/microsoft/shared-folders) guide for more information. | [optional] 
 **starred** | **bool**| Filter for threads that contain one or more starred messages. | [optional] 
 **subject** | **str**| Return threads that contain messages with a matching subject. This filter is case-sensitive and returns partial matches. | [optional] 
 **to** | **str**| Filter for threads that contain messages sent to the specified email address.  For Microsoft grants, Nylas sometimes doesn&#39;t return messages that satisfy the conditions of this query parameter. This is because of a limitation on the provider. Instead, you can use the &#x60;thread_id&#x60; to retrieve a specific conversation. | [optional] 
 **unread** | **bool**| Filter for threads that contain one or more unread messages. | [optional] 

### Return type

[**InlineObject44**](InlineObject44.md)

### Authorization

[ACCESS_TOKEN](../README.md#ACCESS_TOKEN), [NYLAS_API_KEY](../README.md#NYLAS_API_KEY)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | Threads response |  -  |
**400** | Bad Request |  -  |
**401** | Unauthorized |  -  |
**403** | Forbidden |  -  |
**429** | Rate limited. The provider or Nylas throttled the request. If a provider throttles a request and says how long to wait, the &#x60;Retry-After&#x60; header gives that number of seconds. When the header is missing, retry with exponential backoff. See [429 rate limit errors by provider](/docs/api/errors/400-response/#429-rate-limit-errors-by-provider). |  * Retry-After - The number of seconds to wait before retrying, rounded up. Present only when the provider, or Nylas for an Agent Account send, said how long to wait. <br>  |
**504** | Provider Failure |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **get_threads_id**
> InlineObject45 get_threads_id(grant_id, thread_id, select=select, shared_folder_id=shared_folder_id, shared_from=shared_from)

**Synchronous variant:** `get_threads_id_sync(...)` — same parameters and return type, but blocks until completion instead of requiring `await`.

Return a thread

Returns the specified thread.

### Example

* Bearer (NYLAS_ACCESS_TOKEN) Authentication (ACCESS_TOKEN):
* Bearer (NYLAS_API_KEY) Authentication (NYLAS_API_KEY):

```python
import nylas_python_sdk
from nylas_python_sdk.models.inline_object45 import InlineObject45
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
    api_instance = nylas_python_sdk.ThreadsApi(api_client)
    grant_id = 'grant_id_example' # str | ID of the grant to access. Use `/me/` to refer to the grant associated with an access token.
    thread_id = 'thread_id_example' # str | ID of the thread to access. Nylas recommends you URL-encode this field, or you might receive a [`404` error](/docs/api/errors/400-response/) if the ID contains special characters (for example, `#`).
    select = 'select_example' # str | Specify fields that you want Nylas to return, as a comma-separated list (for example, `select=id,updated_at`). This allows you to receive only the portion of object data that you're interested in. You can use `select` to optimize response size and reduce latency by limiting queries to only the information that you need. (optional)
    shared_folder_id = 'shared_folder_id_example' # str | (Microsoft only) When provided, Nylas returns items from the specified shared folder ID. Required when using `shared_from`. This parameter only accepts a single folder ID. Check out the [Shared folders](/docs/provider-guides/microsoft/shared-folders) guide for more information. (optional)
    shared_from = 'shared_from_example' # str | (Microsoft only) When provided, Nylas returns items that were shared from the specified email address. It also accepts grant ID. This parameter only accepts single email address or grant ID. Check out the [Shared folders](/docs/provider-guides/microsoft/shared-folders) guide for more information. (optional)

    try:
        # Return a thread
        api_response = await api_instance.get_threads_id(grant_id, thread_id, select=select, shared_folder_id=shared_folder_id, shared_from=shared_from)
        print("The response of ThreadsApi->get_threads_id:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling ThreadsApi->get_threads_id: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **grant_id** | **str**| ID of the grant to access. Use &#x60;/me/&#x60; to refer to the grant associated with an access token. | 
 **thread_id** | **str**| ID of the thread to access. Nylas recommends you URL-encode this field, or you might receive a [&#x60;404&#x60; error](/docs/api/errors/400-response/) if the ID contains special characters (for example, &#x60;#&#x60;). | 
 **select** | **str**| Specify fields that you want Nylas to return, as a comma-separated list (for example, &#x60;select&#x3D;id,updated_at&#x60;). This allows you to receive only the portion of object data that you&#39;re interested in. You can use &#x60;select&#x60; to optimize response size and reduce latency by limiting queries to only the information that you need. | [optional] 
 **shared_folder_id** | **str**| (Microsoft only) When provided, Nylas returns items from the specified shared folder ID. Required when using &#x60;shared_from&#x60;. This parameter only accepts a single folder ID. Check out the [Shared folders](/docs/provider-guides/microsoft/shared-folders) guide for more information. | [optional] 
 **shared_from** | **str**| (Microsoft only) When provided, Nylas returns items that were shared from the specified email address. It also accepts grant ID. This parameter only accepts single email address or grant ID. Check out the [Shared folders](/docs/provider-guides/microsoft/shared-folders) guide for more information. | [optional] 

### Return type

[**InlineObject45**](InlineObject45.md)

### Authorization

[ACCESS_TOKEN](../README.md#ACCESS_TOKEN), [NYLAS_API_KEY](../README.md#NYLAS_API_KEY)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | Thread response |  -  |
**400** | Bad Request |  -  |
**401** | Unauthorized |  -  |
**403** | Forbidden |  -  |
**404** | Not Found |  -  |
**429** | Rate limited. The provider or Nylas throttled the request. If a provider throttles a request and says how long to wait, the &#x60;Retry-After&#x60; header gives that number of seconds. When the header is missing, retry with exponential backoff. See [429 rate limit errors by provider](/docs/api/errors/400-response/#429-rate-limit-errors-by-provider). |  * Retry-After - The number of seconds to wait before retrying, rounded up. Present only when the provider, or Nylas for an Agent Account send, said how long to wait. <br>  |
**504** | Provider Failure |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **put_threads_id**
> InlineObject45 put_threads_id(grant_id, thread_id, select=select, shared_folder_id=shared_folder_id, shared_from=shared_from, update_thread_payload=update_thread_payload)

**Synchronous variant:** `put_threads_id_sync(...)` — same parameters and return type, but blocks until completion instead of requiring `await`.

Update a thread

Updates the specified thread.

When you make a `PUT` request, Nylas replaces all data in the nested object with the information
included in your request. For more information, see
[Updating objects](/docs/reference/api/#updating-objects).

### Example

* Bearer (NYLAS_ACCESS_TOKEN) Authentication (ACCESS_TOKEN):
* Bearer (NYLAS_API_KEY) Authentication (NYLAS_API_KEY):

```python
import nylas_python_sdk
from nylas_python_sdk.models.inline_object45 import InlineObject45
from nylas_python_sdk.models.update_thread_payload import UpdateThreadPayload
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
    api_instance = nylas_python_sdk.ThreadsApi(api_client)
    grant_id = 'grant_id_example' # str | ID of the grant to access. Use `/me/` to refer to the grant associated with an access token.
    thread_id = 'thread_id_example' # str | ID of the thread to access. Nylas recommends you URL-encode this field, or you might receive a [`404` error](/docs/api/errors/400-response/) if the ID contains special characters (for example, `#`).
    select = 'select_example' # str | Specify fields that you want Nylas to return, as a comma-separated list (for example, `select=id,starred`). This allows you to receive only the portion of object data that you're interested in. You can use `select` to optimize response size and reduce latency by limiting queries to only the information that you need.  Agent Accounts return the full thread object. (optional)
    shared_folder_id = 'shared_folder_id_example' # str | (Microsoft only) When provided, Nylas returns items from the specified shared folder ID. Required when using `shared_from`. This parameter only accepts a single folder ID. Check out the [Shared folders](/docs/provider-guides/microsoft/shared-folders) guide for more information. (optional)
    shared_from = 'shared_from_example' # str | (Microsoft only) When provided, Nylas returns items that were shared from the specified email address. It also accepts grant ID. This parameter only accepts single email address or grant ID. Check out the [Shared folders](/docs/provider-guides/microsoft/shared-folders) guide for more information. (optional)
    update_thread_payload = nylas_python_sdk.UpdateThreadPayload() # UpdateThreadPayload |  (optional)

    try:
        # Update a thread
        api_response = await api_instance.put_threads_id(grant_id, thread_id, select=select, shared_folder_id=shared_folder_id, shared_from=shared_from, update_thread_payload=update_thread_payload)
        print("The response of ThreadsApi->put_threads_id:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling ThreadsApi->put_threads_id: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **grant_id** | **str**| ID of the grant to access. Use &#x60;/me/&#x60; to refer to the grant associated with an access token. | 
 **thread_id** | **str**| ID of the thread to access. Nylas recommends you URL-encode this field, or you might receive a [&#x60;404&#x60; error](/docs/api/errors/400-response/) if the ID contains special characters (for example, &#x60;#&#x60;). | 
 **select** | **str**| Specify fields that you want Nylas to return, as a comma-separated list (for example, &#x60;select&#x3D;id,starred&#x60;). This allows you to receive only the portion of object data that you&#39;re interested in. You can use &#x60;select&#x60; to optimize response size and reduce latency by limiting queries to only the information that you need.  Agent Accounts return the full thread object. | [optional] 
 **shared_folder_id** | **str**| (Microsoft only) When provided, Nylas returns items from the specified shared folder ID. Required when using &#x60;shared_from&#x60;. This parameter only accepts a single folder ID. Check out the [Shared folders](/docs/provider-guides/microsoft/shared-folders) guide for more information. | [optional] 
 **shared_from** | **str**| (Microsoft only) When provided, Nylas returns items that were shared from the specified email address. It also accepts grant ID. This parameter only accepts single email address or grant ID. Check out the [Shared folders](/docs/provider-guides/microsoft/shared-folders) guide for more information. | [optional] 
 **update_thread_payload** | [**UpdateThreadPayload**](UpdateThreadPayload.md)|  | [optional] 

### Return type

[**InlineObject45**](InlineObject45.md)

### Authorization

[ACCESS_TOKEN](../README.md#ACCESS_TOKEN), [NYLAS_API_KEY](../README.md#NYLAS_API_KEY)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | Thread response |  -  |
**400** | Bad Request |  -  |
**401** | Unauthorized |  -  |
**403** | Forbidden |  -  |
**404** | Not Found |  -  |
**429** | Rate limited. The provider or Nylas throttled the request. If a provider throttles a request and says how long to wait, the &#x60;Retry-After&#x60; header gives that number of seconds. When the header is missing, retry with exponential backoff. See [429 rate limit errors by provider](/docs/api/errors/400-response/#429-rate-limit-errors-by-provider). |  * Retry-After - The number of seconds to wait before retrying, rounded up. Present only when the provider, or Nylas for an Agent Account send, said how long to wait. <br>  |
**504** | Provider Failure |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

