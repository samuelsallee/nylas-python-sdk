# nylas_python_sdk.DraftsApi

All URIs are relative to *https://api.us.nylas.com*

Method | HTTP request | Description
------------- | ------------- | -------------
[**delete_drafts_id**](DraftsApi.md#delete_drafts_id) | **DELETE** /v3/grants/{grant_id}/drafts/{draft_id} | Delete a Draft
[**get_draft_id**](DraftsApi.md#get_draft_id) | **GET** /v3/grants/{grant_id}/drafts/{draft_id} | Return a Draft
[**get_drafts**](DraftsApi.md#get_drafts) | **GET** /v3/grants/{grant_id}/drafts | Return all Drafts
[**post_draft**](DraftsApi.md#post_draft) | **POST** /v3/grants/{grant_id}/drafts | Create a Draft
[**put_drafts_id**](DraftsApi.md#put_drafts_id) | **PUT** /v3/grants/{grant_id}/drafts/{draft_id} | Update a draft
[**send_draft_id**](DraftsApi.md#send_draft_id) | **POST** /v3/grants/{grant_id}/drafts/{draft_id} | Send a Draft


# **delete_drafts_id**
> DeleteBookingsId200Response delete_drafts_id(grant_id, draft_id)

**Synchronous variant:** `delete_drafts_id_sync(...)` — same parameters and return type, but blocks until completion instead of requiring `await`.

Delete a Draft

Permanently deletes the specified draft.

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
    api_instance = nylas_python_sdk.DraftsApi(api_client)
    grant_id = 'grant_id_example' # str | ID of the grant to access. Use `/me/` to refer to the grant associated with an access token.
    draft_id = 'draft_id_example' # str | ID of the draft to access. Nylas recommends you URL-encode this field, or you might receive a [`404` error](/docs/api/errors/400-response/) if the ID contains special characters (for example, `#`).

    try:
        # Delete a Draft
        api_response = await api_instance.delete_drafts_id(grant_id, draft_id)
        print("The response of DraftsApi->delete_drafts_id:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling DraftsApi->delete_drafts_id: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **grant_id** | **str**| ID of the grant to access. Use &#x60;/me/&#x60; to refer to the grant associated with an access token. | 
 **draft_id** | **str**| ID of the draft to access. Nylas recommends you URL-encode this field, or you might receive a [&#x60;404&#x60; error](/docs/api/errors/400-response/) if the ID contains special characters (for example, &#x60;#&#x60;). | 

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

# **get_draft_id**
> InlineObject43 get_draft_id(grant_id, draft_id, select=select, query_imap=query_imap)

**Synchronous variant:** `get_draft_id_sync(...)` — same parameters and return type, but blocks until completion instead of requiring `await`.

Return a Draft

Return a draft by ID.

### Example

* Bearer (NYLAS_ACCESS_TOKEN) Authentication (ACCESS_TOKEN):
* Bearer (NYLAS_API_KEY) Authentication (NYLAS_API_KEY):

```python
import nylas_python_sdk
from nylas_python_sdk.models.inline_object43 import InlineObject43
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
    api_instance = nylas_python_sdk.DraftsApi(api_client)
    grant_id = 'grant_id_example' # str | ID of the grant to access. Use `/me/` to refer to the grant associated with an access token.
    draft_id = 'draft_id_example' # str | ID of the draft to access. Nylas recommends you URL-encode this field, or you might receive a [`404` error](/docs/api/errors/400-response/) if the ID contains special characters (for example, `#`).
    select = 'select_example' # str | Specify fields that you want Nylas to return, as a comma-separated list (for example, `select=id,updated_at`). This allows you to receive only the portion of object data that you're interested in. You can use `select` to optimize response size and reduce latency by limiting queries to only the information that you need. (optional)
    query_imap = False # bool | (IMAP, iCloud, and Yahoo only) When `true`, Nylas queries from the IMAP server directly instead of the Nylas database. (optional) (default to False)

    try:
        # Return a Draft
        api_response = await api_instance.get_draft_id(grant_id, draft_id, select=select, query_imap=query_imap)
        print("The response of DraftsApi->get_draft_id:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling DraftsApi->get_draft_id: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **grant_id** | **str**| ID of the grant to access. Use &#x60;/me/&#x60; to refer to the grant associated with an access token. | 
 **draft_id** | **str**| ID of the draft to access. Nylas recommends you URL-encode this field, or you might receive a [&#x60;404&#x60; error](/docs/api/errors/400-response/) if the ID contains special characters (for example, &#x60;#&#x60;). | 
 **select** | **str**| Specify fields that you want Nylas to return, as a comma-separated list (for example, &#x60;select&#x3D;id,updated_at&#x60;). This allows you to receive only the portion of object data that you&#39;re interested in. You can use &#x60;select&#x60; to optimize response size and reduce latency by limiting queries to only the information that you need. | [optional] 
 **query_imap** | **bool**| (IMAP, iCloud, and Yahoo only) When &#x60;true&#x60;, Nylas queries from the IMAP server directly instead of the Nylas database. | [optional] [default to False]

### Return type

[**InlineObject43**](InlineObject43.md)

### Authorization

[ACCESS_TOKEN](../README.md#ACCESS_TOKEN), [NYLAS_API_KEY](../README.md#NYLAS_API_KEY)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | Draft |  -  |
**400** | Bad Request |  -  |
**401** | Unauthorized |  -  |
**403** | Forbidden |  -  |
**404** | Not Found |  -  |
**429** | Rate limited. The provider or Nylas throttled the request. If a provider throttles a request and says how long to wait, the &#x60;Retry-After&#x60; header gives that number of seconds. When the header is missing, retry with exponential backoff. See [429 rate limit errors by provider](/docs/api/errors/400-response/#429-rate-limit-errors-by-provider). |  * Retry-After - The number of seconds to wait before retrying, rounded up. Present only when the provider, or Nylas for an Agent Account send, said how long to wait. <br>  |
**504** | Provider Failure |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **get_drafts**
> InlineObject42 get_drafts(grant_id, limit=limit, page_token=page_token, metadata_pair=metadata_pair, select=select, subject=subject, any_email=any_email, to=to, cc=cc, bcc=bcc, starred=starred, thread_id=thread_id, has_attachment=has_attachment, query_imap=query_imap)

**Synchronous variant:** `get_drafts_sync(...)` — same parameters and return type, but blocks until completion instead of requiring `await`.

Return all Drafts

Return all drafts in the user's Drafts folder.

### Example

* Bearer (NYLAS_ACCESS_TOKEN) Authentication (ACCESS_TOKEN):
* Bearer (NYLAS_API_KEY) Authentication (NYLAS_API_KEY):

```python
import nylas_python_sdk
from nylas_python_sdk.models.inline_object42 import InlineObject42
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
    api_instance = nylas_python_sdk.DraftsApi(api_client)
    grant_id = 'grant_id_example' # str | ID of the grant to access. Use `/me/` to refer to the grant associated with an access token.
    limit = 50 # int | The maximum number of objects to return. See [Pagination](/docs/reference/api/#pagination) for more information. (optional) (default to 50)
    page_token = 'page_token_example' # str | An identifier that specifies which page of data to return. You can get this value from the `next_cursor` response field. See [Pagination](/docs/reference/api/#pagination) for more information. (optional)
    metadata_pair = 'metadata_pair_example' # str | Pass one indexed metadata key/value pair (for example, `?metadata_pair=key1:value`) to search for objects. The key must be `key1`, `key2`, `key3`, `key4`, or `key5`. See [Metadata](/docs/reference/api/#metadata) for more information. (optional)
    select = 'select_example' # str | Specify fields that you want Nylas to return, as a comma-separated list (for example, `select=id,updated_at`). This allows you to receive only the portion of object data that you're interested in. You can use `select` to optimize response size and reduce latency by limiting queries to only the information that you need. (optional)
    subject = 'subject_example' # str | Return items with a matching subject. The filter is case insensitive and will match partial subjects. (optional)
    any_email = 'any_email_example' # str | Return messages that have been sent or received from this comma-separated list of email addresses (for example, `mail1@example.com,mail2@example.com`). You can specify a maximum of 25 email addresses. (optional)
    to = 'to_example' # str | Return items containing messages sent to this email address. (optional)
    cc = 'cc_example' # str | Return items containing messages that were CC'd to this email address. (optional)
    bcc = 'bcc_example' # str | Return items containing messages that were BCC'd to this email address, likely sent from the parent account. (Most SMTP gateways remove BCC information, so this appears only if the user sent the email message, or received it because they were on the BCC list.) (optional)
    starred = True # bool | Return items with one or more starred messages. For EWS, this is only supported for Microsoft Exchange 2010 or later. (optional)
    thread_id = 'thread_id_example' # str | Return items with a matching `thread_id`. (optional)
    has_attachment = True # bool | Return items with attachments. (optional)
    query_imap = False # bool | (IMAP, Yahoo, and iCloud only) When `true`, Nylas queries the IMAP server directly instead of the Nylas database. You also need to set the `in` query parameter in your request so Nylas knows which folder to query. (optional) (default to False)

    try:
        # Return all Drafts
        api_response = await api_instance.get_drafts(grant_id, limit=limit, page_token=page_token, metadata_pair=metadata_pair, select=select, subject=subject, any_email=any_email, to=to, cc=cc, bcc=bcc, starred=starred, thread_id=thread_id, has_attachment=has_attachment, query_imap=query_imap)
        print("The response of DraftsApi->get_drafts:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling DraftsApi->get_drafts: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **grant_id** | **str**| ID of the grant to access. Use &#x60;/me/&#x60; to refer to the grant associated with an access token. | 
 **limit** | **int**| The maximum number of objects to return. See [Pagination](/docs/reference/api/#pagination) for more information. | [optional] [default to 50]
 **page_token** | **str**| An identifier that specifies which page of data to return. You can get this value from the &#x60;next_cursor&#x60; response field. See [Pagination](/docs/reference/api/#pagination) for more information. | [optional] 
 **metadata_pair** | **str**| Pass one indexed metadata key/value pair (for example, &#x60;?metadata_pair&#x3D;key1:value&#x60;) to search for objects. The key must be &#x60;key1&#x60;, &#x60;key2&#x60;, &#x60;key3&#x60;, &#x60;key4&#x60;, or &#x60;key5&#x60;. See [Metadata](/docs/reference/api/#metadata) for more information. | [optional] 
 **select** | **str**| Specify fields that you want Nylas to return, as a comma-separated list (for example, &#x60;select&#x3D;id,updated_at&#x60;). This allows you to receive only the portion of object data that you&#39;re interested in. You can use &#x60;select&#x60; to optimize response size and reduce latency by limiting queries to only the information that you need. | [optional] 
 **subject** | **str**| Return items with a matching subject. The filter is case insensitive and will match partial subjects. | [optional] 
 **any_email** | **str**| Return messages that have been sent or received from this comma-separated list of email addresses (for example, &#x60;mail1@example.com,mail2@example.com&#x60;). You can specify a maximum of 25 email addresses. | [optional] 
 **to** | **str**| Return items containing messages sent to this email address. | [optional] 
 **cc** | **str**| Return items containing messages that were CC&#39;d to this email address. | [optional] 
 **bcc** | **str**| Return items containing messages that were BCC&#39;d to this email address, likely sent from the parent account. (Most SMTP gateways remove BCC information, so this appears only if the user sent the email message, or received it because they were on the BCC list.) | [optional] 
 **starred** | **bool**| Return items with one or more starred messages. For EWS, this is only supported for Microsoft Exchange 2010 or later. | [optional] 
 **thread_id** | **str**| Return items with a matching &#x60;thread_id&#x60;. | [optional] 
 **has_attachment** | **bool**| Return items with attachments. | [optional] 
 **query_imap** | **bool**| (IMAP, Yahoo, and iCloud only) When &#x60;true&#x60;, Nylas queries the IMAP server directly instead of the Nylas database. You also need to set the &#x60;in&#x60; query parameter in your request so Nylas knows which folder to query. | [optional] [default to False]

### Return type

[**InlineObject42**](InlineObject42.md)

### Authorization

[ACCESS_TOKEN](../README.md#ACCESS_TOKEN), [NYLAS_API_KEY](../README.md#NYLAS_API_KEY)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | Drafts |  -  |
**400** | Bad Request |  -  |
**401** | Unauthorized |  -  |
**403** | Forbidden |  -  |
**404** | Not Found |  -  |
**429** | Rate limited. The provider or Nylas throttled the request. If a provider throttles a request and says how long to wait, the &#x60;Retry-After&#x60; header gives that number of seconds. When the header is missing, retry with exponential backoff. See [429 rate limit errors by provider](/docs/api/errors/400-response/#429-rate-limit-errors-by-provider). |  * Retry-After - The number of seconds to wait before retrying, rounded up. Present only when the provider, or Nylas for an Agent Account send, said how long to wait. <br>  |
**504** | Provider Failure |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **post_draft**
> InlineObject43 post_draft(grant_id, drafts=drafts)

**Synchronous variant:** `post_draft_sync(...)` — same parameters and return type, but blocks until completion instead of requiring `await`.

Create a Draft

Creates a draft.

If you provide `tracking_options.domain_name`, Nylas validates the custom hostname and stores its
canonical value with the draft's link click and message open tracking settings. If you omit the
field, Nylas uses its regional tracking hostname when it creates tracking URLs.

For JSON requests, set the `Content-Type` header to `application/json` with no parameters. A
value such as `application/json; charset=utf-8` returns a `400` error.

### Example

* Bearer (NYLAS_ACCESS_TOKEN) Authentication (ACCESS_TOKEN):
* Bearer (NYLAS_API_KEY) Authentication (NYLAS_API_KEY):

```python
import nylas_python_sdk
from nylas_python_sdk.models.drafts import Drafts
from nylas_python_sdk.models.inline_object43 import InlineObject43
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
    api_instance = nylas_python_sdk.DraftsApi(api_client)
    grant_id = 'grant_id_example' # str | ID of the grant to access. Use `/me/` to refer to the grant associated with an access token.
    drafts = nylas_python_sdk.Drafts() # Drafts |  (optional)

    try:
        # Create a Draft
        api_response = await api_instance.post_draft(grant_id, drafts=drafts)
        print("The response of DraftsApi->post_draft:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling DraftsApi->post_draft: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **grant_id** | **str**| ID of the grant to access. Use &#x60;/me/&#x60; to refer to the grant associated with an access token. | 
 **drafts** | [**Drafts**](Drafts.md)|  | [optional] 

### Return type

[**InlineObject43**](InlineObject43.md)

### Authorization

[ACCESS_TOKEN](../README.md#ACCESS_TOKEN), [NYLAS_API_KEY](../README.md#NYLAS_API_KEY)

### HTTP request headers

 - **Content-Type**: application/json, multipart/form-data
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | Draft |  -  |
**400** | Bad Request |  -  |
**401** | Unauthorized |  -  |
**403** | Forbidden |  -  |
**404** | Not Found |  -  |
**429** | Rate limited. The provider or Nylas throttled the request. If a provider throttles a request and says how long to wait, the &#x60;Retry-After&#x60; header gives that number of seconds. When the header is missing, retry with exponential backoff. See [429 rate limit errors by provider](/docs/api/errors/400-response/#429-rate-limit-errors-by-provider). |  * Retry-After - The number of seconds to wait before retrying, rounded up. Present only when the provider, or Nylas for an Agent Account send, said how long to wait. <br>  |
**504** | Provider Failure |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **put_drafts_id**
> InlineObject43 put_drafts_id(grant_id, draft_id, select=select, drafts1=drafts1)

**Synchronous variant:** `put_drafts_id_sync(...)` — same parameters and return type, but blocks until completion instead of requiring `await`.

Update a draft

Updates the specified draft.

When you make a `PUT` request, Nylas replaces all data in the nested object with the information
included in your request. For more information, see
[Updating objects](/docs/reference/api/#updating-objects).

For tracking settings, an explicit `tracking_options.domain_name` replaces the draft's previous
custom tracking hostname after validation. If you omit `domain_name` while updating other tracking
options, the draft inherits its existing custom hostname. Disabling both `links` and `opens` clears
the stored hostname. If you enable either option again without a hostname, Nylas uses its regional
tracking hostname.

### Example

* Bearer (NYLAS_ACCESS_TOKEN) Authentication (ACCESS_TOKEN):
* Bearer (NYLAS_API_KEY) Authentication (NYLAS_API_KEY):

```python
import nylas_python_sdk
from nylas_python_sdk.models.drafts1 import Drafts1
from nylas_python_sdk.models.inline_object43 import InlineObject43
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
    api_instance = nylas_python_sdk.DraftsApi(api_client)
    grant_id = 'grant_id_example' # str | ID of the grant to access. Use `/me/` to refer to the grant associated with an access token.
    draft_id = 'draft_id_example' # str | ID of the draft to access. Nylas recommends you URL-encode this field, or you might receive a [`404` error](/docs/api/errors/400-response/) if the ID contains special characters (for example, `#`).
    select = 'select_example' # str | Specify fields that you want Nylas to return, as a comma-separated list (for example, `select=id,updated_at`). This allows you to receive only the portion of object data that you're interested in. You can use `select` to optimize response size and reduce latency by limiting queries to only the information that you need. (optional)
    drafts1 = nylas_python_sdk.Drafts1() # Drafts1 |  (optional)

    try:
        # Update a draft
        api_response = await api_instance.put_drafts_id(grant_id, draft_id, select=select, drafts1=drafts1)
        print("The response of DraftsApi->put_drafts_id:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling DraftsApi->put_drafts_id: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **grant_id** | **str**| ID of the grant to access. Use &#x60;/me/&#x60; to refer to the grant associated with an access token. | 
 **draft_id** | **str**| ID of the draft to access. Nylas recommends you URL-encode this field, or you might receive a [&#x60;404&#x60; error](/docs/api/errors/400-response/) if the ID contains special characters (for example, &#x60;#&#x60;). | 
 **select** | **str**| Specify fields that you want Nylas to return, as a comma-separated list (for example, &#x60;select&#x3D;id,updated_at&#x60;). This allows you to receive only the portion of object data that you&#39;re interested in. You can use &#x60;select&#x60; to optimize response size and reduce latency by limiting queries to only the information that you need. | [optional] 
 **drafts1** | [**Drafts1**](Drafts1.md)|  | [optional] 

### Return type

[**InlineObject43**](InlineObject43.md)

### Authorization

[ACCESS_TOKEN](../README.md#ACCESS_TOKEN), [NYLAS_API_KEY](../README.md#NYLAS_API_KEY)

### HTTP request headers

 - **Content-Type**: application/json, multipart/form-data
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | Draft |  -  |
**400** | Bad Request |  -  |
**401** | Unauthorized |  -  |
**403** | Forbidden |  -  |
**404** | Not Found |  -  |
**429** | Rate limited. The provider or Nylas throttled the request. If a provider throttles a request and says how long to wait, the &#x60;Retry-After&#x60; header gives that number of seconds. When the header is missing, retry with exponential backoff. See [429 rate limit errors by provider](/docs/api/errors/400-response/#429-rate-limit-errors-by-provider). |  * Retry-After - The number of seconds to wait before retrying, rounded up. Present only when the provider, or Nylas for an Agent Account send, said how long to wait. <br>  |
**504** | Provider Failure |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **send_draft_id**
> InlineObject32 send_draft_id(grant_id, draft_id, select=select)

**Synchronous variant:** `send_draft_id_sync(...)` — same parameters and return type, but blocks until completion instead of requiring `await`.

Send a Draft

Sends the specified draft as a message and returns the sent message object. This request has no
body. To add a [signature](/docs/v3/email/signatures/), set `signature_id` when you
[create](/docs/reference/api/drafts/post-draft/) or
[update](/docs/reference/api/drafts/put-drafts-id/) the draft.

### Queued sends on Agent Accounts

When an Agent Account sends faster than its
[per-second rate limit](/docs/v3/agent-accounts/send-limits/#per-second-send-rate-limit), Nylas
can queue the draft instead of rejecting it, and returns `202 Accepted` with the message object.
Queued drafts are sent in order, usually within seconds. A draft at the back of a full queue can
take up to 90 seconds. Subscribe to `message.delivered` to confirm
that a queued draft went out, and to `message.send_failed` to learn if it couldn't be sent. A
draft that fails to send stays in the Drafts folder. See
[Send queueing](/docs/v3/agent-accounts/send-limits/#send-queueing).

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
    api_instance = nylas_python_sdk.DraftsApi(api_client)
    grant_id = 'grant_id_example' # str | ID of the grant to access. Use `/me/` to refer to the grant associated with an access token.
    draft_id = 'draft_id_example' # str | ID of the draft to access. Nylas recommends you URL-encode this field, or you might receive a [`404` error](/docs/api/errors/400-response/) if the ID contains special characters (for example, `#`).
    select = 'select_example' # str | Specify fields that you want Nylas to return, as a comma-separated list (for example, `select=id,updated_at`). This allows you to receive only the portion of object data that you're interested in. You can use `select` to optimize response size and reduce latency by limiting queries to only the information that you need. (optional)

    try:
        # Send a Draft
        api_response = await api_instance.send_draft_id(grant_id, draft_id, select=select)
        print("The response of DraftsApi->send_draft_id:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling DraftsApi->send_draft_id: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **grant_id** | **str**| ID of the grant to access. Use &#x60;/me/&#x60; to refer to the grant associated with an access token. | 
 **draft_id** | **str**| ID of the draft to access. Nylas recommends you URL-encode this field, or you might receive a [&#x60;404&#x60; error](/docs/api/errors/400-response/) if the ID contains special characters (for example, &#x60;#&#x60;). | 
 **select** | **str**| Specify fields that you want Nylas to return, as a comma-separated list (for example, &#x60;select&#x3D;id,updated_at&#x60;). This allows you to receive only the portion of object data that you&#39;re interested in. You can use &#x60;select&#x60; to optimize response size and reduce latency by limiting queries to only the information that you need. | [optional] 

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
**202** | Send queued. An Agent Account returns &#x60;202&#x60; when it sends faster than its per-second rate limit and Nylas queues the draft to send shortly after. The response has the same message object as a &#x60;200&#x60;. See [Send queueing](/docs/v3/agent-accounts/send-limits/#send-queueing). |  -  |
**400** | Bad Request |  -  |
**401** | Unauthorized |  -  |
**403** | Forbidden |  -  |
**404** | Not Found |  -  |
**429** | Rate limited. The provider or Nylas throttled the request. If a provider throttles a request and says how long to wait, the &#x60;Retry-After&#x60; header gives that number of seconds. When the header is missing, retry with exponential backoff. See [429 rate limit errors by provider](/docs/api/errors/400-response/#429-rate-limit-errors-by-provider). |  * Retry-After - The number of seconds to wait before retrying, rounded up. Present only when the provider, or Nylas for an Agent Account send, said how long to wait. <br>  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

