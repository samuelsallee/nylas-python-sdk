# nylas_python_sdk.ManageGrantsApi

All URIs are relative to *https://api.us.nylas.com*

Method | HTTP request | Description
------------- | ------------- | -------------
[**byo_auth**](ManageGrantsApi.md#byo_auth) | **POST** /v3/connect/custom | Bring Your Own Authentication
[**delete_grant_by_id**](ManageGrantsApi.md#delete_grant_by_id) | **DELETE** /v3/grants/{grantId} | Delete a grant
[**delete_grant_setting**](ManageGrantsApi.md#delete_grant_setting) | **DELETE** /v3/grants/{grant_id}/settings/{setting_name} | Delete a grant setting
[**get_all_grants**](ManageGrantsApi.md#get_all_grants) | **GET** /v3/grants | Return all grants
[**get_grant_by_access_token**](ManageGrantsApi.md#get_grant_by_access_token) | **GET** /v3/grants/me | Get current grant
[**get_grant_by_id**](ManageGrantsApi.md#get_grant_by_id) | **GET** /v3/grants/{grantId} | Get a grant
[**get_grant_setting**](ManageGrantsApi.md#get_grant_setting) | **GET** /v3/grants/{grant_id}/settings/{setting_name} | Get a grant setting
[**get_grant_settings**](ManageGrantsApi.md#get_grant_settings) | **GET** /v3/grants/{grant_id}/settings | Get grant settings
[**patch_grant_by_id**](ManageGrantsApi.md#patch_grant_by_id) | **PATCH** /v3/grants/{grantId} | Update a grant
[**put_grant_setting**](ManageGrantsApi.md#put_grant_setting) | **PUT** /v3/grants/{grant_id}/settings/{setting_name} | Create or replace a grant setting


# **byo_auth**
> ByoAuth201Response byo_auth(byo_auth_request)

**Synchronous variant:** `byo_auth_sync(...)` — same parameters and return type, but blocks until completion instead of requiring `await`.

Bring Your Own Authentication

Manually creates a grant using the Bring Your Own (BYO) Authentication flow. If you're handling the
OAuth flow in your own project or you want to migrate existing users, BYO Auth lets you provide
the user's `refresh_token` to create a grant.

If a user previously authenticated with your Nylas application using the same email address, Nylas
detects this and re-authenticates their existing grant instead of creating a new one. The API
response contains the user's existing `grant_id`.

### Supported providers

Pick the request body variant that matches your provider:

- **Refresh token** — OAuth providers (`google`, `microsoft`, `yahoo`, `zoom`) using a standard refresh token.
- **Credential override** — OAuth providers, but using a stored [credential record](/docs/reference/api/connector-credentials/) to swap in different client credentials.
- **Microsoft bulk auth** — Microsoft App Permissions. Requires a [connector credential](/docs/reference/api/connector-credentials/create_credential/) and the [admin consent flow](/docs/v3/auth/bulk-auth-grants/#step-3-get-admin-consent).
- **Google bulk auth** — Google Service Accounts. Requires a [connector credential](/docs/reference/api/connector-credentials/create_credential/) and the [Service Account flow](/docs/v3/auth/bulk-auth-grants/#create-google-bulk-authentication-grants).
- **IMAP** — direct IMAP/SMTP credentials for any IMAP provider.
- **iCloud** — an iCloud email address plus an [Apple app password](https://support.apple.com/en-us/HT204397).
- **EWS** — on-premises Microsoft Exchange; hosted Exchange should use Microsoft Graph instead.
- **Zoom Meetings** — Zoom OAuth. Your OAuth app must include the [granular scopes](https://developers.zoom.us/docs/integrations/oauth-scopes-granular/) `meeting:write:meeting`, `meeting:update:meeting`, and `meeting:delete:meeting`.
- **Nylas (Agent Account)** — a fully Nylas-hosted [Agent Account](/docs/v3/agent-accounts/) email and calendar mailbox on a domain you've registered with Nylas.

### Example

* Bearer (NYLAS_API_KEY) Authentication (NYLAS_API_KEY):

```python
import nylas_python_sdk
from nylas_python_sdk.models.byo_auth201_response import ByoAuth201Response
from nylas_python_sdk.models.byo_auth_request import ByoAuthRequest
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
    api_instance = nylas_python_sdk.ManageGrantsApi(api_client)
    byo_auth_request = nylas_python_sdk.ByoAuthRequest() # ByoAuthRequest | 

    try:
        # Bring Your Own Authentication
        api_response = await api_instance.byo_auth(byo_auth_request)
        print("The response of ManageGrantsApi->byo_auth:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling ManageGrantsApi->byo_auth: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **byo_auth_request** | [**ByoAuthRequest**](ByoAuthRequest.md)|  | 

### Return type

[**ByoAuth201Response**](ByoAuth201Response.md)

### Authorization

[NYLAS_API_KEY](../README.md#NYLAS_API_KEY)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**201** | Grant Created |  -  |
**400** | Bad Request |  -  |
**401** | Not Authenticated |  -  |
**403** | Forbidden |  -  |
**404** | Not Found. Returned when you create an Agent Account and the domain of its email address isn&#39;t registered. |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **delete_grant_by_id**
> DeleteBookingsId200Response delete_grant_by_id(grant_id)

**Synchronous variant:** `delete_grant_by_id_sync(...)` — same parameters and return type, but blocks until completion instead of requiring `await`.

Delete a grant

Delete an existing grant by ID. You cannot re-authenticate the deleted grant. If you try to re-authenticate it, Nylas creates a new grant instead.

**Before deleting a grant, consider whether re-authentication is the better option.** Deleting a grant is permanent: object IDs may change (especially for IMAP providers), sync state resets, and tracking links break. See [Handling expired grants](https://developer.nylas.com/docs/dev-guide/best-practices/grant-lifecycle/) for details.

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
    api_instance = nylas_python_sdk.ManageGrantsApi(api_client)
    grant_id = '5967ca40-a2d8-4ee0-a0e0-6f18ace39a90' # str | The ID of the grant. You can also pass the grant's email address.

    try:
        # Delete a grant
        api_response = await api_instance.delete_grant_by_id(grant_id)
        print("The response of ManageGrantsApi->delete_grant_by_id:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling ManageGrantsApi->delete_grant_by_id: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **grant_id** | **str**| The ID of the grant. You can also pass the grant&#39;s email address. | 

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
**401** | Not Authenticated |  -  |
**403** | Forbidden |  -  |
**404** | Not Found |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **delete_grant_setting**
> DeleteBookingsId200Response delete_grant_setting(grant_id, setting_name)

**Synchronous variant:** `delete_grant_setting_sync(...)` — same parameters and return type, but blocks until completion instead of requiring `await`.

Delete a grant setting

Removes the setting and returns the grant to that setting's default behavior.
[Get grant settings](/docs/reference/api/manage-grants/get_grant_settings/) describes each
setting's default.

Returns `200` whether or not the setting had a value, so retrying the request is safe.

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
    api_instance = nylas_python_sdk.ManageGrantsApi(api_client)
    grant_id = '5967ca40-a2d8-4ee0-a0e0-6f18ace39a90' # str | ID of the grant to access.
    setting_name = 'setting_name_example' # str | The setting name. Request and response bodies use the same name as the JSON key.

    try:
        # Delete a grant setting
        api_response = await api_instance.delete_grant_setting(grant_id, setting_name)
        print("The response of ManageGrantsApi->delete_grant_setting:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling ManageGrantsApi->delete_grant_setting: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **grant_id** | **str**| ID of the grant to access. | 
 **setting_name** | **str**| The setting name. Request and response bodies use the same name as the JSON key. | 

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
**401** | Not Authenticated |  -  |
**403** | Forbidden |  -  |
**404** | Not Found |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **get_all_grants**
> GetAllGrants200Response get_all_grants(account_id=account_id, account_ids=account_ids, before=before, email=email, grant_status=grant_status, ip=ip, limit=limit, offset=offset, order_by=order_by, provider=provider, since=since, sort_by=sort_by, workspace_id=workspace_id)

**Synchronous variant:** `get_all_grants_sync(...)` — same parameters and return type, but blocks until completion instead of requiring `await`.

Return all grants

Returns all grants in your Nylas application.

The response doesn't include `limit` or `offset`. To page through results, increase `offset`
until `data` contains fewer items than `limit`.

### Example

* Bearer (NYLAS_API_KEY) Authentication (NYLAS_API_KEY):

```python
import nylas_python_sdk
from nylas_python_sdk.models.get_all_grants200_response import GetAllGrants200Response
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
    api_instance = nylas_python_sdk.ManageGrantsApi(api_client)
    account_id = 'account_id_example' # str | Returns grants with a matching v2 Nylas account ID. Only applicable for grants migrated from Nylas v2. (optional)
    account_ids = 'account_ids_example' # str | Returns grants with a matching list of v2 Nylas account IDs. Only applicable for grants migrated from Nylas v2. (optional)
    before = 56 # int | Returns grants whose `created_at` value is less than or equal to the defined value, in seconds using the Unix timestamp format. (optional)
    email = 'nyla@example.com' # str | Returns grants with a matching `email`. (optional)
    grant_status = 'grant_status_example' # str | Filters for only valid or invalid grants. (optional)
    ip = 'ip_example' # str | Returns grants with a matching IP address. (optional)
    limit = 10 # int | The maximum number of grants to return. See [Pagination](/docs/reference/api/#pagination) for more information. (optional) (default to 10)
    offset = 0 # int | The offset value for the request. See [Pagination](/docs/reference/api/#pagination) for more information. (optional) (default to 0)
    order_by = 'desc' # str | The order in which Nylas should sort results for the request. (optional) (default to 'desc')
    provider = 'provider_example' # str | Returns grants with a matching `provider`. (optional)
    since = 56 # int | Returns grants whose `created_at` value is greater than or equal to the defined value, in seconds using the Unix timestamp format. (optional)
    sort_by = 'created_at' # str | The field Nylas should use to sort results for the request. (optional) (default to 'created_at')
    workspace_id = 'workspace_id_example' # str | Returns grants in the specified workspace. (optional)

    try:
        # Return all grants
        api_response = await api_instance.get_all_grants(account_id=account_id, account_ids=account_ids, before=before, email=email, grant_status=grant_status, ip=ip, limit=limit, offset=offset, order_by=order_by, provider=provider, since=since, sort_by=sort_by, workspace_id=workspace_id)
        print("The response of ManageGrantsApi->get_all_grants:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling ManageGrantsApi->get_all_grants: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **account_id** | **str**| Returns grants with a matching v2 Nylas account ID. Only applicable for grants migrated from Nylas v2. | [optional] 
 **account_ids** | **str**| Returns grants with a matching list of v2 Nylas account IDs. Only applicable for grants migrated from Nylas v2. | [optional] 
 **before** | **int**| Returns grants whose &#x60;created_at&#x60; value is less than or equal to the defined value, in seconds using the Unix timestamp format. | [optional] 
 **email** | **str**| Returns grants with a matching &#x60;email&#x60;. | [optional] 
 **grant_status** | **str**| Filters for only valid or invalid grants. | [optional] 
 **ip** | **str**| Returns grants with a matching IP address. | [optional] 
 **limit** | **int**| The maximum number of grants to return. See [Pagination](/docs/reference/api/#pagination) for more information. | [optional] [default to 10]
 **offset** | **int**| The offset value for the request. See [Pagination](/docs/reference/api/#pagination) for more information. | [optional] [default to 0]
 **order_by** | **str**| The order in which Nylas should sort results for the request. | [optional] [default to &#39;desc&#39;]
 **provider** | **str**| Returns grants with a matching &#x60;provider&#x60;. | [optional] 
 **since** | **int**| Returns grants whose &#x60;created_at&#x60; value is greater than or equal to the defined value, in seconds using the Unix timestamp format. | [optional] 
 **sort_by** | **str**| The field Nylas should use to sort results for the request. | [optional] [default to &#39;created_at&#39;]
 **workspace_id** | **str**| Returns grants in the specified workspace. | [optional] 

### Return type

[**GetAllGrants200Response**](GetAllGrants200Response.md)

### Authorization

[NYLAS_API_KEY](../README.md#NYLAS_API_KEY)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | Success. Returns an array of Grant objects. |  -  |
**400** | Error: Bad request. Returned when a query parameter can&#39;t be parsed. |  -  |
**401** | Error: Not authenticated |  -  |
**403** | Forbidden |  -  |
**404** | Error: not found |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **get_grant_by_access_token**
> GetGrantById200Response get_grant_by_access_token()

**Synchronous variant:** `get_grant_by_access_token_sync(...)` — same parameters and return type, but blocks until completion instead of requiring `await`.

Get current grant

Gets a grant using current access token

### Example

* Bearer (NYLAS_ACCESS_TOKEN) Authentication (ACCESS_TOKEN):

```python
import nylas_python_sdk
from nylas_python_sdk.models.get_grant_by_id200_response import GetGrantById200Response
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

# Enter a context with an instance of the API client
async with nylas_python_sdk.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = nylas_python_sdk.ManageGrantsApi(api_client)

    try:
        # Get current grant
        api_response = await api_instance.get_grant_by_access_token()
        print("The response of ManageGrantsApi->get_grant_by_access_token:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling ManageGrantsApi->get_grant_by_access_token: %s\n" % e)
```



### Parameters

This endpoint does not need any parameter.

### Return type

[**GetGrantById200Response**](GetGrantById200Response.md)

### Authorization

[ACCESS_TOKEN](../README.md#ACCESS_TOKEN)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | Returns Grant object |  -  |
**401** | Not Authenticated |  -  |
**404** | Not Found |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **get_grant_by_id**
> GetGrantById200Response get_grant_by_id(grant_id, expose_aliases=expose_aliases)

**Synchronous variant:** `get_grant_by_id_sync(...)` — same parameters and return type, but blocks until completion instead of requiring `await`.

Get a grant

Gets a grant with the provided ID.

If the grant's `grant_status` is `invalid`, the grant has expired and needs to be re-authenticated. See [Handling expired grants](https://developer.nylas.com/docs/dev-guide/best-practices/grant-lifecycle/) for best practices on detection and recovery.

### Example

* Bearer (NYLAS_API_KEY) Authentication (NYLAS_API_KEY):

```python
import nylas_python_sdk
from nylas_python_sdk.models.get_grant_by_id200_response import GetGrantById200Response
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
    api_instance = nylas_python_sdk.ManageGrantsApi(api_client)
    grant_id = '5967ca40-a2d8-4ee0-a0e0-6f18ace39a90' # str | The ID of the grant. You can also pass the grant's email address.
    expose_aliases = False # bool | If set to `true`, the response will include an array of email aliases associated with the grant. Applicable only for Google and Microsoft grants. Not set by default. For Microsoft, aliases are only available for Microsoft 365 / Exchange Online mailboxes. Free Outlook.com (consumer) accounts have no aliases to expose, so the `email_aliases` field is omitted from the response entirely. Email aliases are only returned for the called API, not stored in the grant object permanently. (optional) (default to False)

    try:
        # Get a grant
        api_response = await api_instance.get_grant_by_id(grant_id, expose_aliases=expose_aliases)
        print("The response of ManageGrantsApi->get_grant_by_id:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling ManageGrantsApi->get_grant_by_id: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **grant_id** | **str**| The ID of the grant. You can also pass the grant&#39;s email address. | 
 **expose_aliases** | **bool**| If set to &#x60;true&#x60;, the response will include an array of email aliases associated with the grant. Applicable only for Google and Microsoft grants. Not set by default. For Microsoft, aliases are only available for Microsoft 365 / Exchange Online mailboxes. Free Outlook.com (consumer) accounts have no aliases to expose, so the &#x60;email_aliases&#x60; field is omitted from the response entirely. Email aliases are only returned for the called API, not stored in the grant object permanently. | [optional] [default to False]

### Return type

[**GetGrantById200Response**](GetGrantById200Response.md)

### Authorization

[NYLAS_API_KEY](../README.md#NYLAS_API_KEY)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | Returns Grant object |  -  |
**401** | Not Authenticated |  -  |
**403** | Forbidden |  -  |
**404** | Not Found |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **get_grant_setting**
> InlineObject2 get_grant_setting(grant_id, setting_name)

**Synchronous variant:** `get_grant_setting_sync(...)` — same parameters and return type, but blocks until completion instead of requiring `await`.

Get a grant setting

Returns one setting for the grant, in the same shape as
[Get grant settings](/docs/reference/api/manage-grants/get_grant_settings/). If the setting isn't
set, its value is `null`.

### Example

* Bearer (NYLAS_API_KEY) Authentication (NYLAS_API_KEY):

```python
import nylas_python_sdk
from nylas_python_sdk.models.inline_object2 import InlineObject2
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
    api_instance = nylas_python_sdk.ManageGrantsApi(api_client)
    grant_id = '5967ca40-a2d8-4ee0-a0e0-6f18ace39a90' # str | ID of the grant to access.
    setting_name = 'setting_name_example' # str | The setting name. Request and response bodies use the same name as the JSON key.

    try:
        # Get a grant setting
        api_response = await api_instance.get_grant_setting(grant_id, setting_name)
        print("The response of ManageGrantsApi->get_grant_setting:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling ManageGrantsApi->get_grant_setting: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **grant_id** | **str**| ID of the grant to access. | 
 **setting_name** | **str**| The setting name. Request and response bodies use the same name as the JSON key. | 

### Return type

[**InlineObject2**](InlineObject2.md)

### Authorization

[NYLAS_API_KEY](../README.md#NYLAS_API_KEY)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | OK |  -  |
**401** | Not Authenticated |  -  |
**403** | Forbidden |  -  |
**404** | Not Found |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **get_grant_settings**
> InlineObject2 get_grant_settings(grant_id)

**Synchronous variant:** `get_grant_settings_sync(...)` — same parameters and return type, but blocks until completion instead of requiring `await`.

Get grant settings

Returns every public setting for the grant, one key per setting. A setting that isn't set is
`null`. The response schema describes each setting.

### Example

* Bearer (NYLAS_API_KEY) Authentication (NYLAS_API_KEY):

```python
import nylas_python_sdk
from nylas_python_sdk.models.inline_object2 import InlineObject2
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
    api_instance = nylas_python_sdk.ManageGrantsApi(api_client)
    grant_id = '5967ca40-a2d8-4ee0-a0e0-6f18ace39a90' # str | ID of the grant to access.

    try:
        # Get grant settings
        api_response = await api_instance.get_grant_settings(grant_id)
        print("The response of ManageGrantsApi->get_grant_settings:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling ManageGrantsApi->get_grant_settings: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **grant_id** | **str**| ID of the grant to access. | 

### Return type

[**InlineObject2**](InlineObject2.md)

### Authorization

[NYLAS_API_KEY](../README.md#NYLAS_API_KEY)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | OK |  -  |
**401** | Not Authenticated |  -  |
**403** | Forbidden |  -  |
**404** | Not Found |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **patch_grant_by_id**
> GetGrantById200Response patch_grant_by_id(grant_id, patch_grant_by_id_request)

**Synchronous variant:** `patch_grant_by_id_sync(...)` — same parameters and return type, but blocks until completion instead of requiring `await`.

Update a grant

Updates the specified grant's display name, provider settings, scope data, or workspace.

**Common use cases:**

- **Rotate a refresh token** — If you obtain a new `refresh_token` from a provider (for example, after a user re-consents in your own OAuth flow), you can update the grant's stored token without deleting and recreating the grant. Pass the new token in `settings.refresh_token`.
- **Update provider settings** — For non-OAuth providers such as iCloud and IMAP, you can update the credentials and connection settings stored for the grant.
- **Rename an Agent Account** — Set `name` to change the default `From` name on messages the account sends.

Omitted top-level fields remain unchanged. Nylas does not deep merge a non-empty `settings` object
with the grant's stored settings. Include all provider-required fields for the settings update. An empty
`settings` object is accepted as a no-op. For more information, see
[Updating objects](/docs/reference/api/#updating-objects).

### Example

* Bearer (NYLAS_API_KEY) Authentication (NYLAS_API_KEY):

```python
import nylas_python_sdk
from nylas_python_sdk.models.get_grant_by_id200_response import GetGrantById200Response
from nylas_python_sdk.models.patch_grant_by_id_request import PatchGrantByIdRequest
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
    api_instance = nylas_python_sdk.ManageGrantsApi(api_client)
    grant_id = '5967ca40-a2d8-4ee0-a0e0-6f18ace39a90' # str | The ID of the grant. You can also pass the grant's email address.
    patch_grant_by_id_request = nylas_python_sdk.PatchGrantByIdRequest() # PatchGrantByIdRequest | 

    try:
        # Update a grant
        api_response = await api_instance.patch_grant_by_id(grant_id, patch_grant_by_id_request)
        print("The response of ManageGrantsApi->patch_grant_by_id:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling ManageGrantsApi->patch_grant_by_id: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **grant_id** | **str**| The ID of the grant. You can also pass the grant&#39;s email address. | 
 **patch_grant_by_id_request** | [**PatchGrantByIdRequest**](PatchGrantByIdRequest.md)|  | 

### Return type

[**GetGrantById200Response**](GetGrantById200Response.md)

### Authorization

[NYLAS_API_KEY](../README.md#NYLAS_API_KEY)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | Returns a partial Grant object. It contains the fields from the request, along with fields such as &#x60;id&#x60;, &#x60;provider&#x60;, &#x60;created_at&#x60;, and &#x60;updated_at&#x60;. It doesn&#39;t include &#x60;grant_status&#x60;, &#x60;email&#x60;, or &#x60;workspace_id&#x60;, and it includes &#x60;name&#x60; only when the request sets it. To get the full Grant object, make a [Get a grant](/docs/reference/api/manage-grants/get_grant_by_id/) request. |  -  |
**400** | Bad Request |  -  |
**401** | Not Authenticated |  -  |
**403** | Forbidden |  -  |
**404** | Not Found |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **put_grant_setting**
> InlineObject2 put_grant_setting(grant_id, setting_name, put_grant_setting_request)

**Synchronous variant:** `put_grant_setting_sync(...)` — same parameters and return type, but blocks until completion instead of requiring `await`.

Create or replace a grant setting

Creates the setting, or replaces it if it already exists. Send the value under the same key as
`setting_name`. You don't need to know whether the grant already has a value, and retrying the
same request is safe. What each setting accepts is in the request body schema.

### Example

* Bearer (NYLAS_API_KEY) Authentication (NYLAS_API_KEY):

```python
import nylas_python_sdk
from nylas_python_sdk.models.inline_object2 import InlineObject2
from nylas_python_sdk.models.put_grant_setting_request import PutGrantSettingRequest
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
    api_instance = nylas_python_sdk.ManageGrantsApi(api_client)
    grant_id = '5967ca40-a2d8-4ee0-a0e0-6f18ace39a90' # str | ID of the grant to access.
    setting_name = 'setting_name_example' # str | The setting name. Request and response bodies use the same name as the JSON key.
    put_grant_setting_request = {synced-calendars=[jane@example.com, c_3a7d1e5b@group.calendar.google.com]} # PutGrantSettingRequest | 

    try:
        # Create or replace a grant setting
        api_response = await api_instance.put_grant_setting(grant_id, setting_name, put_grant_setting_request)
        print("The response of ManageGrantsApi->put_grant_setting:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling ManageGrantsApi->put_grant_setting: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **grant_id** | **str**| ID of the grant to access. | 
 **setting_name** | **str**| The setting name. Request and response bodies use the same name as the JSON key. | 
 **put_grant_setting_request** | [**PutGrantSettingRequest**](PutGrantSettingRequest.md)|  | 

### Return type

[**InlineObject2**](InlineObject2.md)

### Authorization

[NYLAS_API_KEY](../README.md#NYLAS_API_KEY)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | OK |  -  |
**400** | Bad Request |  -  |
**401** | Not Authenticated |  -  |
**403** | Forbidden |  -  |
**404** | Not Found |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

