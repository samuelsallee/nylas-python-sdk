# nylas_python_sdk.AuthenticationAPIsApi

All URIs are relative to *https://api.us.nylas.com*

Method | HTTP request | Description
------------- | ------------- | -------------
[**byo_auth**](AuthenticationAPIsApi.md#byo_auth) | **POST** /v3/connect/custom | Bring Your Own Authentication
[**exchange_oauth2_token**](AuthenticationAPIsApi.md#exchange_oauth2_token) | **POST** /v3/connect/token | Hosted OAuth - Token exchange
[**get_oauth2_flow**](AuthenticationAPIsApi.md#get_oauth2_flow) | **GET** /v3/connect/auth | Hosted OAuth - Authorization Request
[**info_oauth2_token**](AuthenticationAPIsApi.md#info_oauth2_token) | **GET** /v3/connect/tokeninfo | OAuth Token Info
[**revoke_oauth2_token_and_grant**](AuthenticationAPIsApi.md#revoke_oauth2_token_and_grant) | **POST** /v3/connect/revoke | Hosted OAuth - Revoke OAuth token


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
    api_instance = nylas_python_sdk.AuthenticationAPIsApi(api_client)
    byo_auth_request = nylas_python_sdk.ByoAuthRequest() # ByoAuthRequest | 

    try:
        # Bring Your Own Authentication
        api_response = await api_instance.byo_auth(byo_auth_request)
        print("The response of AuthenticationAPIsApi->byo_auth:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling AuthenticationAPIsApi->byo_auth: %s\n" % e)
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

# **exchange_oauth2_token**
> Data exchange_oauth2_token(exchange_oauth2_token_request)

**Synchronous variant:** `exchange_oauth2_token_sync(...)` — same parameters and return type, but blocks until completion instead of requiring `await`.

Hosted OAuth - Token exchange

The standard OAuth token endpoint for Hosted Authentication. This endpoint doesn't require authentication, as it is part of the auth process.
You can pass one of the following `grant_type` values:
- `authorization_code`: Exchange the `code` Nylas returns from the OAuth 2.0 authorization flow for tokens (`access_token` and `refresh_token`). - `refresh_token`: Use the existing `refresh_token` for an existing grant to issue a new `access_token`.
 - `client_credentials`: Issue a new short-lived (1 hour) `access_token` using an existing `grant_id`. You _must_ pass your API key in the `client_secret` field. This is mainly used in Scheduler implementations.

This endpoint accepts both `application/json` and `application/x-www-form-urlencoded` request body types. The body parameters are the same for both, with the same naming conventions.
For more information, see the [Hosted authentication with access token documentation](/docs/v3/auth/hosted-oauth-accesstoken/).
### Failed token exchange requests
Each OAuth `code` is a unique, one-time-use credential. If your token exchange fails, you must restart the OAuth process. If you try to pass the original `code` in another token exchange request, the provider rejects the `code` and Nylas returns an error.

### Example


```python
import nylas_python_sdk
from nylas_python_sdk.models.data import Data
from nylas_python_sdk.models.exchange_oauth2_token_request import ExchangeOauth2TokenRequest
from nylas_python_sdk.rest import ApiException
from pprint import pprint

# Defining the host is optional and defaults to https://api.us.nylas.com
# See configuration.py for a list of all supported configuration parameters.
configuration = nylas_python_sdk.Configuration(
    host = "https://api.us.nylas.com"
)


# Enter a context with an instance of the API client
async with nylas_python_sdk.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = nylas_python_sdk.AuthenticationAPIsApi(api_client)
    exchange_oauth2_token_request = nylas_python_sdk.ExchangeOauth2TokenRequest() # ExchangeOauth2TokenRequest | 

    try:
        # Hosted OAuth - Token exchange
        api_response = await api_instance.exchange_oauth2_token(exchange_oauth2_token_request)
        print("The response of AuthenticationAPIsApi->exchange_oauth2_token:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling AuthenticationAPIsApi->exchange_oauth2_token: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **exchange_oauth2_token_request** | [**ExchangeOauth2TokenRequest**](ExchangeOauth2TokenRequest.md)|  | 

### Return type

[**Data**](Data.md)

### Authorization

No authorization required

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | The token exchange was successful. |  -  |
**400** | The token exchange was unsuccessful. Nylas returns a message with a description, and a link to troubleshooting documentation. |  -  |
**401** | The request is missing &#x60;client_id&#x60; or &#x60;grant_type&#x60;, the &#x60;client_id&#x60; is invalid, or the request body is empty or malformed. |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **get_oauth2_flow**
> get_oauth2_flow(client_id, redirect_uri, response_type, provider=provider, scope=scope, prompt=prompt, state=state, login_hint=login_hint, access_type=access_type, code_challenge=code_challenge, code_challenge_method=code_challenge_method, credential_id=credential_id, options=options)

**Synchronous variant:** `get_oauth2_flow_sync(...)` — same parameters and return type, but blocks until completion instead of requiring `await`.

Hosted OAuth - Authorization Request

The initial OAuth 2.0 authorization request. Use this endpoint with the required query parameters to start the OAuth 2.0 process. The query parameters pass details to the Nylas API about how the user should authenticate, and where they should go after authenticating.
This endpoint supports the authorization code flow and optional PKCE settings for client-side only applications. For more information, see the  [Hosted OAuth with access token](/docs/v3/auth/hosted-oauth-accesstoken/) and [Hosted OAuth with access token and PKCE](/docs/v3/auth/hosted-oauth-accesstoken/#create-grants-with-oauth-2.0-and-pkce) documentation.

### Example


```python
import nylas_python_sdk
from nylas_python_sdk.rest import ApiException
from pprint import pprint

# Defining the host is optional and defaults to https://api.us.nylas.com
# See configuration.py for a list of all supported configuration parameters.
configuration = nylas_python_sdk.Configuration(
    host = "https://api.us.nylas.com"
)


# Enter a context with an instance of the API client
async with nylas_python_sdk.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = nylas_python_sdk.AuthenticationAPIsApi(api_client)
    client_id = 'client_id_example' # str | Your Nylas application's client ID (or application ID).
    redirect_uri = 'redirect_uri=https%3A%2F%2Fapp.example.com&' # str | Your project's callback URI (used as the OAuth `redirect_uri`). This is where the OAuth provider sends a user after they authenticate using Hosted OAuth. This must be URL-encoded.
    response_type = 'response_type_example' # str | Specifies the type of response Nylas returns for the authorization flow. Should be set to `code` for the OAuth 2.0 flow, and `adminconsent` for the Microsoft admin consent service flow.
    provider = 'google' # str | The connector provider type that you set up with Nylas for this application. If the provider isn't set, the user is directed to the Nylas Hosted login page and prompted to select their provider. Multiple providers can be set as a comma-separated list.  Accepted values are `google`, `microsoft`, `imap`, `icloud`, `yahoo`, `ews`, `zoom`, `virtual-calendar`, and `nylas` (Agent Accounts). (optional)
    scope = 'scope_example' # str | A space-delimited list of scopes that identify the resources that your application may access on the user's behalf. If no scopes are set, Nylas uses the default connector scopes. (optional)
    prompt = 'none' # str | (Optional) The prompt for the Hosted login page. This parameter can accept multiple values separated by a comma, without spaces in between. The order of the prompts affects the UI of the Hosted login page.  If `provider` is not set, the user is redirected to the provider page directly, and the prompt is ignored. (optional) (default to 'none')
    state = 'state_example' # str | (Optional) The state of the grant, returned after authentication. The maximum length is 1024 characters. (optional)
    login_hint = 'login_hint_example' # str | Prefill the login name (usually the email address) during the authentication flow. If a grant already exists for the provided email address, Nylas automatically re-authenticates the grant. (optional)
    access_type = 'access_type_example' # str | Specifies whether Nylas should return a refresh token along with the exchange token. This isn't suitable for client-side or JavaScript applications. (optional)
    code_challenge = 'e96bf6686a3c3510e9e927db7069cb1cba9b99b022f49483a6ce3270809e68a2' # str | Specifies a Base64-encoded `code_verifier` without padding. The verifier is used as a server-side challenge during the authorization code exchange. (optional)
    code_challenge_method = 'plain' # str | Specifies the method used to encode the `code_verifier`. The verifier is used as a server-side challenge during the authorization code exchange. (optional) (default to 'plain')
    credential_id = 'e19f8e1a-eb1c-41c0-b6a6-d2e59daf7f47' # str | The ID of an existing Nylas connector's credential record. If you set the `response_type` value to `code` then you can use the credential to override an OAuth connector's default settings and create a grant. You need to [create a credential record](/docs/reference/api/connector-credentials/create_credential/) before you can make a credential override request. If not provided, connector's default \"active_credential_id\" is used. If you set the `response_type` value to `adminconsent`, with provider Microsoft, then this will be the OAuth of Microsoft's Service Account Admin Consent flow. You need to [set up the Microsoft connector with an Admin Consent credential before you can make this request](/docs/v3/auth/bulk-auth-grants/#create-microsoft-bulk-authentication-grants). (optional)
    options = 'options=exclude_google_granted_scopes' # str | (Google only) Set to `exclude_google_granted_scopes` to exclude Google-granted scopes from the authorization request. (optional)

    try:
        # Hosted OAuth - Authorization Request
        await api_instance.get_oauth2_flow(client_id, redirect_uri, response_type, provider=provider, scope=scope, prompt=prompt, state=state, login_hint=login_hint, access_type=access_type, code_challenge=code_challenge, code_challenge_method=code_challenge_method, credential_id=credential_id, options=options)
    except Exception as e:
        print("Exception when calling AuthenticationAPIsApi->get_oauth2_flow: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **client_id** | **str**| Your Nylas application&#39;s client ID (or application ID). | 
 **redirect_uri** | **str**| Your project&#39;s callback URI (used as the OAuth &#x60;redirect_uri&#x60;). This is where the OAuth provider sends a user after they authenticate using Hosted OAuth. This must be URL-encoded. | 
 **response_type** | **str**| Specifies the type of response Nylas returns for the authorization flow. Should be set to &#x60;code&#x60; for the OAuth 2.0 flow, and &#x60;adminconsent&#x60; for the Microsoft admin consent service flow. | 
 **provider** | **str**| The connector provider type that you set up with Nylas for this application. If the provider isn&#39;t set, the user is directed to the Nylas Hosted login page and prompted to select their provider. Multiple providers can be set as a comma-separated list.  Accepted values are &#x60;google&#x60;, &#x60;microsoft&#x60;, &#x60;imap&#x60;, &#x60;icloud&#x60;, &#x60;yahoo&#x60;, &#x60;ews&#x60;, &#x60;zoom&#x60;, &#x60;virtual-calendar&#x60;, and &#x60;nylas&#x60; (Agent Accounts). | [optional] 
 **scope** | **str**| A space-delimited list of scopes that identify the resources that your application may access on the user&#39;s behalf. If no scopes are set, Nylas uses the default connector scopes. | [optional] 
 **prompt** | **str**| (Optional) The prompt for the Hosted login page. This parameter can accept multiple values separated by a comma, without spaces in between. The order of the prompts affects the UI of the Hosted login page.  If &#x60;provider&#x60; is not set, the user is redirected to the provider page directly, and the prompt is ignored. | [optional] [default to &#39;none&#39;]
 **state** | **str**| (Optional) The state of the grant, returned after authentication. The maximum length is 1024 characters. | [optional] 
 **login_hint** | **str**| Prefill the login name (usually the email address) during the authentication flow. If a grant already exists for the provided email address, Nylas automatically re-authenticates the grant. | [optional] 
 **access_type** | **str**| Specifies whether Nylas should return a refresh token along with the exchange token. This isn&#39;t suitable for client-side or JavaScript applications. | [optional] 
 **code_challenge** | **str**| Specifies a Base64-encoded &#x60;code_verifier&#x60; without padding. The verifier is used as a server-side challenge during the authorization code exchange. | [optional] 
 **code_challenge_method** | **str**| Specifies the method used to encode the &#x60;code_verifier&#x60;. The verifier is used as a server-side challenge during the authorization code exchange. | [optional] [default to &#39;plain&#39;]
 **credential_id** | **str**| The ID of an existing Nylas connector&#39;s credential record. If you set the &#x60;response_type&#x60; value to &#x60;code&#x60; then you can use the credential to override an OAuth connector&#39;s default settings and create a grant. You need to [create a credential record](/docs/reference/api/connector-credentials/create_credential/) before you can make a credential override request. If not provided, connector&#39;s default \&quot;active_credential_id\&quot; is used. If you set the &#x60;response_type&#x60; value to &#x60;adminconsent&#x60;, with provider Microsoft, then this will be the OAuth of Microsoft&#39;s Service Account Admin Consent flow. You need to [set up the Microsoft connector with an Admin Consent credential before you can make this request](/docs/v3/auth/bulk-auth-grants/#create-microsoft-bulk-authentication-grants). | [optional] 
 **options** | **str**| (Google only) Set to &#x60;exclude_google_granted_scopes&#x60; to exclude Google-granted scopes from the authorization request. | [optional] 

### Return type

void (empty response body)

### Authorization

No authorization required

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: text/html

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**302** | Redirects the user into the Nylas Hosted authentication flow, which then redirects them to the provider&#39;s authorization page. Sandbox applications redirect to a sandbox warning page at &#x60;/v3/connect/sandbox-warning&#x60; first. |  * Location - Location header. <br>  |
**400** | The request is invalid. Nylas returns an HTML error page for the user&#39;s browser. The page includes the error message, and has no JSON error object and no &#x60;request_id&#x60;. |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **info_oauth2_token**
> InfoOauth2Token200Response info_oauth2_token(id_token=id_token, access_token=access_token)

**Synchronous variant:** `info_oauth2_token_sync(...)` — same parameters and return type, but blocks until completion instead of requiring `await`.

OAuth Token Info

Get info about a specific token based on the identifier you include. Use _either_ the ID Token or Access Token.</br></br>**Note**: Because Nylas uses the schema outlined in [RFC 9068](https://datatracker.ietf.org/doc/html/rfc9068#name-requesting-a-jwt-access-tok) to ensure that it is compatible with all OAuth libraries in all languages, the format for this endpoint is different from the other OAuth endpoints.


### Example


```python
import nylas_python_sdk
from nylas_python_sdk.models.info_oauth2_token200_response import InfoOauth2Token200Response
from nylas_python_sdk.rest import ApiException
from pprint import pprint

# Defining the host is optional and defaults to https://api.us.nylas.com
# See configuration.py for a list of all supported configuration parameters.
configuration = nylas_python_sdk.Configuration(
    host = "https://api.us.nylas.com"
)


# Enter a context with an instance of the API client
async with nylas_python_sdk.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = nylas_python_sdk.AuthenticationAPIsApi(api_client)
    id_token = 'id_token_example' # str | ID token (optional)
    access_token = 'access_token_example' # str | Access token (optional)

    try:
        # OAuth Token Info
        api_response = await api_instance.info_oauth2_token(id_token=id_token, access_token=access_token)
        print("The response of AuthenticationAPIsApi->info_oauth2_token:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling AuthenticationAPIsApi->info_oauth2_token: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **id_token** | **str**| ID token | [optional] 
 **access_token** | **str**| Access token | [optional] 

### Return type

[**InfoOauth2Token200Response**](InfoOauth2Token200Response.md)

### Authorization

No authorization required

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | Returns token info. If you pass the token in the &#x60;Authorization&#x60; header instead of a query parameter, Nylas returns the token info object directly, without the &#x60;request_id&#x60; and &#x60;data&#x60; wrapper. |  -  |
**400** | The query is invalid. Pass exactly one of &#x60;id_token&#x60; or &#x60;access_token&#x60;. |  -  |
**401** | The token is invalid, expired, or revoked. |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **revoke_oauth2_token_and_grant**
> str revoke_oauth2_token_and_grant(token)

**Synchronous variant:** `revoke_oauth2_token_and_grant_sync(...)` — same parameters and return type, but blocks until completion instead of requiring `await`.

Hosted OAuth - Revoke OAuth token

Revokes the specified OAuth access token. When you revoke the token, Nylas _doesn't_ revoke the
grant or the associated provider token. This means that a user can re-authenticate to get a new
access token for the existing grant, so their `grant_id` doesn't change.

If you revoke a Nylas access token, Nylas also revokes all child tokens and the parent
`refresh_token` attached to the access token.

### Example


```python
import nylas_python_sdk
from nylas_python_sdk.rest import ApiException
from pprint import pprint

# Defining the host is optional and defaults to https://api.us.nylas.com
# See configuration.py for a list of all supported configuration parameters.
configuration = nylas_python_sdk.Configuration(
    host = "https://api.us.nylas.com"
)


# Enter a context with an instance of the API client
async with nylas_python_sdk.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = nylas_python_sdk.AuthenticationAPIsApi(api_client)
    token = 'token_example' # str | The token to revoke

    try:
        # Hosted OAuth - Revoke OAuth token
        api_response = await api_instance.revoke_oauth2_token_and_grant(token)
        print("The response of AuthenticationAPIsApi->revoke_oauth2_token_and_grant:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling AuthenticationAPIsApi->revoke_oauth2_token_and_grant: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **token** | **str**| The token to revoke | 

### Return type

**str**

### Authorization

No authorization required

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | The token was revoked successfully. |  -  |
**400** | Bad Request |  -  |
**401** | The token couldn&#39;t be revoked because it&#39;s missing, invalid, expired, or already revoked. |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

