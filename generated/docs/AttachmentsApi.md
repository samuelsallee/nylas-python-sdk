# nylas_python_sdk.AttachmentsApi

All URIs are relative to *https://api.us.nylas.com*

Method | HTTP request | Description
------------- | ------------- | -------------
[**complete_attachment_upload_session**](AttachmentsApi.md#complete_attachment_upload_session) | **POST** /v3/grants/{grant_id}/attachment-uploads/{attachment_id}/complete | Complete an attachment upload session
[**create_attachment_upload_session**](AttachmentsApi.md#create_attachment_upload_session) | **POST** /v3/grants/{grant_id}/attachment-uploads | Create an attachment upload session
[**get_attachments_id**](AttachmentsApi.md#get_attachments_id) | **GET** /v3/grants/{grant_id}/attachments/{attachment_id} | Return Attachment metadata
[**get_attachments_id_download**](AttachmentsApi.md#get_attachments_id_download) | **GET** /v3/grants/{grant_id}/attachments/{attachment_id}/download | Download an Attachment


# **complete_attachment_upload_session**
> CompleteAttachmentUploadSession200Response complete_attachment_upload_session(grant_id, attachment_id)

**Synchronous variant:** `complete_attachment_upload_session_sync(...)` — same parameters and return type, but blocks until completion instead of requiring `await`.

Complete an attachment upload session

Finalize an attachment upload session after the file has been uploaded to the pre-signed URL.
Nylas verifies that the upload succeeded in storage and, if `size` was declared on session
creation, that the uploaded byte count matches the declared size.

After completion, reference the attachment in a [send](/docs/reference/api/messages/send-message/)
or [draft](/docs/reference/api/drafts/put-drafts-id/) request by passing
`{ "id": "<attachment_id>" }` in the `attachments` array.

**Retention note:** By default, the uploaded file is deleted from storage when `expires_at`
passes (one hour after session creation). Plan your send to occur inside this window. The
attachment metadata row is retained for 60 days for observability.

**Supported providers:** Microsoft (Outlook / Exchange via Graph) only. Grants for other
providers are rejected with a `401 Unauthorized` error.

For the full upload flow, see
[Send large attachments](/docs/v3/email/send-large-attachments/).

### Example

* Bearer (NYLAS_ACCESS_TOKEN) Authentication (ACCESS_TOKEN):
* Bearer (NYLAS_API_KEY) Authentication (NYLAS_API_KEY):

```python
import nylas_python_sdk
from nylas_python_sdk.models.complete_attachment_upload_session200_response import CompleteAttachmentUploadSession200Response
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
    api_instance = nylas_python_sdk.AttachmentsApi(api_client)
    grant_id = 'grant_id_example' # str | The ID of the grant the upload session belongs to.
    attachment_id = 'attachment_id_example' # str | The ID of the attachment upload session to complete.

    try:
        # Complete an attachment upload session
        api_response = await api_instance.complete_attachment_upload_session(grant_id, attachment_id)
        print("The response of AttachmentsApi->complete_attachment_upload_session:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling AttachmentsApi->complete_attachment_upload_session: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **grant_id** | **str**| The ID of the grant the upload session belongs to. | 
 **attachment_id** | **str**| The ID of the attachment upload session to complete. | 

### Return type

[**CompleteAttachmentUploadSession200Response**](CompleteAttachmentUploadSession200Response.md)

### Authorization

[ACCESS_TOKEN](../README.md#ACCESS_TOKEN), [NYLAS_API_KEY](../README.md#NYLAS_API_KEY)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | Upload session completed successfully. The attachment is now ready to use in a send or draft. |  -  |
**401** | Unauthorized. Returned when the provider is not Microsoft, the grant lacks the required scopes (&#x60;Mail.Send&#x60;, &#x60;Mail.ReadWrite&#x60;, or &#x60;Mail.ReadWrite.Shared&#x60;), or the upload session belongs to a different grant. Nylas checks the provider and scopes before it looks up the &#x60;attachment_id&#x60;. |  -  |
**403** | Forbidden |  -  |
**404** | The grant or the &#x60;attachment_id&#x60; does not exist. |  -  |
**409** | The upload session has already been completed (&#x60;status: ready&#x60;) or has failed (&#x60;status: failed&#x60;). |  -  |
**410** | The upload session has expired. Returned when the session was previously marked &#x60;expired&#x60; by the cleanup job, or when &#x60;expires_at&#x60; has already passed at the time &#x60;/complete&#x60; is called. |  -  |
**422** | Upload verification failed. Returned when the file is not found in storage, when the uploaded size does not match the &#x60;size&#x60; declared on session creation, or when no &#x60;size&#x60; was declared and the uploaded object is empty. |  -  |
**500** | Internal error. Returned on storage or database failures during verification. |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **create_attachment_upload_session**
> CreateAttachmentUploadSession201Response create_attachment_upload_session(grant_id, create_attachment_upload_session_request)

**Synchronous variant:** `create_attachment_upload_session_sync(...)` — same parameters and return type, but blocks until completion instead of requiring `await`.

Create an attachment upload session

Create a resumable upload session for a large attachment (up to 150 MB). Returns a pre-signed URL
where you upload the file bytes directly using `PUT`.

Upload sessions expire **one hour** after creation. Once you upload the file to the returned URL,
call the [complete endpoint](/docs/reference/api/attachments/complete-attachment-upload-session/)
to finalize the upload. After completion, reference the `attachment_id` in a send or draft request.

**Supported providers:** Microsoft (Outlook / Exchange via Graph) only. Grants for Google, IMAP,
Yahoo, iCloud, and EWS are rejected with a `401 Unauthorized` error.

**Required Microsoft scopes** (at least one): `Mail.Send`, `Mail.ReadWrite`, or `Mail.ReadWrite.Shared`.

For the full flow, prerequisites, and error handling, see
[Send large attachments](/docs/v3/email/send-large-attachments/).

### Example

* Bearer (NYLAS_ACCESS_TOKEN) Authentication (ACCESS_TOKEN):
* Bearer (NYLAS_API_KEY) Authentication (NYLAS_API_KEY):

```python
import nylas_python_sdk
from nylas_python_sdk.models.create_attachment_upload_session201_response import CreateAttachmentUploadSession201Response
from nylas_python_sdk.models.create_attachment_upload_session_request import CreateAttachmentUploadSessionRequest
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
    api_instance = nylas_python_sdk.AttachmentsApi(api_client)
    grant_id = 'grant_id_example' # str | The ID of the grant to create the upload session for.
    create_attachment_upload_session_request = nylas_python_sdk.CreateAttachmentUploadSessionRequest() # CreateAttachmentUploadSessionRequest | Attachment upload session details.

    try:
        # Create an attachment upload session
        api_response = await api_instance.create_attachment_upload_session(grant_id, create_attachment_upload_session_request)
        print("The response of AttachmentsApi->create_attachment_upload_session:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling AttachmentsApi->create_attachment_upload_session: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **grant_id** | **str**| The ID of the grant to create the upload session for. | 
 **create_attachment_upload_session_request** | [**CreateAttachmentUploadSessionRequest**](CreateAttachmentUploadSessionRequest.md)| Attachment upload session details. | 

### Return type

[**CreateAttachmentUploadSession201Response**](CreateAttachmentUploadSession201Response.md)

### Authorization

[ACCESS_TOKEN](../README.md#ACCESS_TOKEN), [NYLAS_API_KEY](../README.md#NYLAS_API_KEY)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**201** | Upload session created. |  -  |
**400** | Bad request. Returned when &#x60;filename&#x60; or &#x60;content_type&#x60; is missing, when &#x60;size&#x60; is negative or zero, when &#x60;size&#x60; exceeds the 150 MB maximum, or when the request body is not valid JSON. |  -  |
**401** | Unauthorized. Returned when the provider is not Microsoft, or the grant lacks the required scopes (&#x60;Mail.Send&#x60;, &#x60;Mail.ReadWrite&#x60;, or &#x60;Mail.ReadWrite.Shared&#x60;). |  -  |
**403** | Forbidden |  -  |
**404** | The grant does not exist. |  -  |
**500** | Internal error. Returned on storage or database failures (for example, the GCS resumable upload URL could not be initiated). |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **get_attachments_id**
> InlineObject48 get_attachments_id(grant_id, attachment_id, message_id, select=select, query_imap=query_imap)

**Synchronous variant:** `get_attachments_id_sync(...)` — same parameters and return type, but blocks until completion instead of requiring `await`.

Return Attachment metadata

Returns the metadata of the specified attachment.

### Example

* Bearer (NYLAS_ACCESS_TOKEN) Authentication (ACCESS_TOKEN):
* Bearer (NYLAS_API_KEY) Authentication (NYLAS_API_KEY):

```python
import nylas_python_sdk
from nylas_python_sdk.models.inline_object48 import InlineObject48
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
    api_instance = nylas_python_sdk.AttachmentsApi(api_client)
    grant_id = 'grant_id_example' # str | ID of the grant to access. Use `/me/` to refer to the grant associated with an access token.
    attachment_id = 'attachment_id_example' # str | ID of the attachment to access. Nylas recommends you URL-encode this field, or you might receive a [`404` error](/docs/api/errors/400-response/) if the ID contains special characters (for example, `#`).
    message_id = 'message_id_example' # str | ID of the message the specified attachment belongs to.
    select = 'select_example' # str | Specify fields that you want Nylas to return, as a comma-separated list (for example, `select=id,size`). This allows you to receive only the portion of object data that you're interested in. You can use `select` to optimize response size and reduce latency by limiting queries to only the information that you need.  Agent Accounts return the full attachment object. (optional)
    query_imap = False # bool | (IMAP, iCloud, and Yahoo only) When `true`, Nylas queries from the IMAP server directly instead of the Nylas database. (optional) (default to False)

    try:
        # Return Attachment metadata
        api_response = await api_instance.get_attachments_id(grant_id, attachment_id, message_id, select=select, query_imap=query_imap)
        print("The response of AttachmentsApi->get_attachments_id:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling AttachmentsApi->get_attachments_id: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **grant_id** | **str**| ID of the grant to access. Use &#x60;/me/&#x60; to refer to the grant associated with an access token. | 
 **attachment_id** | **str**| ID of the attachment to access. Nylas recommends you URL-encode this field, or you might receive a [&#x60;404&#x60; error](/docs/api/errors/400-response/) if the ID contains special characters (for example, &#x60;#&#x60;). | 
 **message_id** | **str**| ID of the message the specified attachment belongs to. | 
 **select** | **str**| Specify fields that you want Nylas to return, as a comma-separated list (for example, &#x60;select&#x3D;id,size&#x60;). This allows you to receive only the portion of object data that you&#39;re interested in. You can use &#x60;select&#x60; to optimize response size and reduce latency by limiting queries to only the information that you need.  Agent Accounts return the full attachment object. | [optional] 
 **query_imap** | **bool**| (IMAP, iCloud, and Yahoo only) When &#x60;true&#x60;, Nylas queries from the IMAP server directly instead of the Nylas database. | [optional] [default to False]

### Return type

[**InlineObject48**](InlineObject48.md)

### Authorization

[ACCESS_TOKEN](../README.md#ACCESS_TOKEN), [NYLAS_API_KEY](../README.md#NYLAS_API_KEY)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | Attachment metadata |  -  |
**400** | Bad Request |  -  |
**401** | Unauthorized |  -  |
**403** | Forbidden |  -  |
**404** | Not Found |  -  |
**429** | Rate limited. The provider or Nylas throttled the request. If a provider throttles a request and says how long to wait, the &#x60;Retry-After&#x60; header gives that number of seconds. When the header is missing, retry with exponential backoff. See [429 rate limit errors by provider](/docs/api/errors/400-response/#429-rate-limit-errors-by-provider). |  * Retry-After - The number of seconds to wait before retrying, rounded up. Present only when the provider, or Nylas for an Agent Account send, said how long to wait. <br>  |
**504** | Provider Failure |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **get_attachments_id_download**
> bytes get_attachments_id_download(grant_id, attachment_id, message_id, query_imap=query_imap)

**Synchronous variant:** `get_attachments_id_download_sync(...)` — same parameters and return type, but blocks until completion instead of requiring `await`.

Download an Attachment

Returns and downloads the specified attachment.

### Example

* Bearer (NYLAS_ACCESS_TOKEN) Authentication (ACCESS_TOKEN):
* Bearer (NYLAS_API_KEY) Authentication (NYLAS_API_KEY):

```python
import nylas_python_sdk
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
    api_instance = nylas_python_sdk.AttachmentsApi(api_client)
    grant_id = 'grant_id_example' # str | ID of the grant to access. Use `/me/` to refer to the grant associated with an access token.
    attachment_id = 'attachment_id_example' # str | ID of the attachment to access. Nylas recommends you URL-encode this field, or you might receive a [`404` error](/docs/api/errors/400-response/) if the ID contains special characters (for example, `#`).
    message_id = 'message_id_example' # str | ID of the message the specified attachment belongs to.
    query_imap = False # bool | (IMAP, Yahoo, and iCloud only) When `true`, Nylas downloads the attachment directly from the IMAP server instead of the Nylas database. (optional) (default to False)

    try:
        # Download an Attachment
        api_response = await api_instance.get_attachments_id_download(grant_id, attachment_id, message_id, query_imap=query_imap)
        print("The response of AttachmentsApi->get_attachments_id_download:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling AttachmentsApi->get_attachments_id_download: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **grant_id** | **str**| ID of the grant to access. Use &#x60;/me/&#x60; to refer to the grant associated with an access token. | 
 **attachment_id** | **str**| ID of the attachment to access. Nylas recommends you URL-encode this field, or you might receive a [&#x60;404&#x60; error](/docs/api/errors/400-response/) if the ID contains special characters (for example, &#x60;#&#x60;). | 
 **message_id** | **str**| ID of the message the specified attachment belongs to. | 
 **query_imap** | **bool**| (IMAP, Yahoo, and iCloud only) When &#x60;true&#x60;, Nylas downloads the attachment directly from the IMAP server instead of the Nylas database. | [optional] [default to False]

### Return type

**bytes**

### Authorization

[ACCESS_TOKEN](../README.md#ACCESS_TOKEN), [NYLAS_API_KEY](../README.md#NYLAS_API_KEY)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/octet-stream, application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | The attached file as a binary stream. The &#x60;Content-Type&#x60; header depends on the provider. For Google grants, it&#39;s the MIME type of the attachment. For Agent Accounts, it&#39;s &#x60;application/octet-stream&#x60;. Use the [Return Attachment Metadata endpoint](/docs/reference/api/attachments/get-attachments-id/) to get the MIME type of the file. |  * Content-Type - The MIME type of the attachment (for example, &#x60;application/ics; name&#x3D;\&quot;invite.ics\&quot;&#x60;), or &#x60;application/octet-stream&#x60;. <br>  * Content-Disposition - (Google only) The content disposition and file name of the attachment (for example, &#x60;attachment; filename&#x3D;\&quot;invite.ics\&quot;&#x60;). <br>  |
**400** | Bad Request |  -  |
**401** | Unauthorized |  -  |
**403** | Forbidden |  -  |
**404** | Not Found |  -  |
**429** | Rate limited. The provider or Nylas throttled the request. If a provider throttles a request and says how long to wait, the &#x60;Retry-After&#x60; header gives that number of seconds. When the header is missing, retry with exponential backoff. See [429 rate limit errors by provider](/docs/api/errors/400-response/#429-rate-limit-errors-by-provider). |  * Retry-After - The number of seconds to wait before retrying, rounded up. Present only when the provider, or Nylas for an Agent Account send, said how long to wait. <br>  |
**504** | Provider Failure |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

