# nylas_python_sdk.ManageAPIKeysApi

All URIs are relative to *https://api.us.nylas.com*

Method | HTTP request | Description
------------- | ------------- | -------------
[**create_api_key**](ManageAPIKeysApi.md#create_api_key) | **POST** /v3/admin/applications/{application_id}/api-keys | Create API key
[**delete_api_key**](ManageAPIKeysApi.md#delete_api_key) | **DELETE** /v3/admin/applications/{application_id}/api-keys/{api_key_id} | Delete API key
[**get_api_key**](ManageAPIKeysApi.md#get_api_key) | **GET** /v3/admin/applications/{application_id}/api-keys/{api_key_id} | Get API key
[**get_api_keys**](ManageAPIKeysApi.md#get_api_keys) | **GET** /v3/admin/applications/{application_id}/api-keys | Get all API keys


# **create_api_key**
> CreateApiKey200Response create_api_key(application_id, x_nylas_signature, x_nylas_kid, x_nylas_nonce, x_nylas_timestamp, create_api_key_request=create_api_key_request)

**Synchronous variant:** `create_api_key_sync(...)` — same parameters and return type, but blocks until completion instead of requiring `await`.

Create API key

<div id="admonition-warning">⚠️ <b>Before you can use the Manage API Keys endpoints, you need to <a href="/docs/reference/api/manage-api-keys/">create a Nylas Service Account</a></b>.</div>

Creates an API key for the specified Nylas application.

Authenticate with the `X-Nylas-Signature`, `X-Nylas-Kid`, `X-Nylas-Nonce`, and `X-Nylas-Timestamp` headers only. Don't send an `Authorization` header.

### Example


```python
import nylas_python_sdk
from nylas_python_sdk.models.create_api_key200_response import CreateApiKey200Response
from nylas_python_sdk.models.create_api_key_request import CreateApiKeyRequest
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
    api_instance = nylas_python_sdk.ManageAPIKeysApi(api_client)
    application_id = 'application_id_example' # str | ID of the Nylas application to access.
    x_nylas_signature = 'x_nylas_signature_example' # str | A Base64-encoded signature using your private key's RSA with a 2048-bit key and an SHA-256 hashed string of the path, method, timestamp, nonce, and payload.
    x_nylas_kid = 'x_nylas_kid_example' # str | The `private_key_id` from your Service Account JSON file.
    x_nylas_nonce = 'x_nylas_nonce_example' # str | A randomly generated nonce. Each request needs to have a unique nonce. If you try to reuse a nonce, Nylas rejects the request. For Create API key requests, the nonce must be 16 to 20 characters long.
    x_nylas_timestamp = 56 # int | The time when you submit your request, in seconds using the Unix timestamp format. This timestamp should fall within a 5-minute window of your real request time. The value must be a whole number.
    create_api_key_request = nylas_python_sdk.CreateApiKeyRequest() # CreateApiKeyRequest |  (optional)

    try:
        # Create API key
        api_response = await api_instance.create_api_key(application_id, x_nylas_signature, x_nylas_kid, x_nylas_nonce, x_nylas_timestamp, create_api_key_request=create_api_key_request)
        print("The response of ManageAPIKeysApi->create_api_key:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling ManageAPIKeysApi->create_api_key: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **application_id** | **str**| ID of the Nylas application to access. | 
 **x_nylas_signature** | **str**| A Base64-encoded signature using your private key&#39;s RSA with a 2048-bit key and an SHA-256 hashed string of the path, method, timestamp, nonce, and payload. | 
 **x_nylas_kid** | **str**| The &#x60;private_key_id&#x60; from your Service Account JSON file. | 
 **x_nylas_nonce** | **str**| A randomly generated nonce. Each request needs to have a unique nonce. If you try to reuse a nonce, Nylas rejects the request. For Create API key requests, the nonce must be 16 to 20 characters long. | 
 **x_nylas_timestamp** | **int**| The time when you submit your request, in seconds using the Unix timestamp format. This timestamp should fall within a 5-minute window of your real request time. The value must be a whole number. | 
 **create_api_key_request** | [**CreateApiKeyRequest**](CreateApiKeyRequest.md)|  | [optional] 

### Return type

[**CreateApiKey200Response**](CreateApiKey200Response.md)

### Authorization

No authorization required

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | OK |  -  |
**400** | Bad request. Common causes:  - Nylas couldn&#39;t verify the signature. - The Service Account doesn&#39;t exist, is expired, or doesn&#39;t have the required scope. - The &#x60;name&#x60; or &#x60;expires_in&#x60; value is invalid, or another API key in the application has the same name. - The nonce is invalid. - The API key doesn&#39;t exist. |  -  |
**401** | Unauthorized. Common causes:  - A signature header is missing or malformed. - The &#x60;api_key_id&#x60; in the path is malformed. - Nylas couldn&#39;t parse the JSON request body. |  -  |
**403** | Forbidden. The request includes an &#x60;Authorization&#x60; header with an IAM API key. Authenticate with the signature headers only. |  -  |
**429** | Rate limited. The provider or Nylas throttled the request. If a provider throttles a request and says how long to wait, the &#x60;Retry-After&#x60; header gives that number of seconds. When the header is missing, retry with exponential backoff. See [429 rate limit errors by provider](/docs/api/errors/400-response/#429-rate-limit-errors-by-provider). |  * Retry-After - The number of seconds to wait before retrying, rounded up. Present only when the provider, or Nylas for an Agent Account send, said how long to wait. <br>  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **delete_api_key**
> DeleteApiKey200Response delete_api_key(application_id, api_key_id, x_nylas_signature, x_nylas_kid, x_nylas_nonce, x_nylas_timestamp)

**Synchronous variant:** `delete_api_key_sync(...)` — same parameters and return type, but blocks until completion instead of requiring `await`.

Delete API key

<div id="admonition-warning">⚠️ <b>Before you can use the Manage API Keys endpoints, you need to <a href="/docs/api/v3/admin/#tag--Manage-API-keys--nylas-service-account">create a Nylas Service Account</a></b>.</div>

Deletes the specified API key.

Authenticate with the `X-Nylas-Signature`, `X-Nylas-Kid`, `X-Nylas-Nonce`, and `X-Nylas-Timestamp` headers only. Don't send an `Authorization` header.

### Example


```python
import nylas_python_sdk
from nylas_python_sdk.models.delete_api_key200_response import DeleteApiKey200Response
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
    api_instance = nylas_python_sdk.ManageAPIKeysApi(api_client)
    application_id = 'application_id_example' # str | ID of the Nylas application to access.
    api_key_id = 'api_key_id_example' # str | ID of the API key to access.
    x_nylas_signature = 'x_nylas_signature_example' # str | A Base64-encoded signature using your private key's RSA with a 2048-bit key and an SHA-256 hashed string of the path, method, timestamp, nonce, and payload.
    x_nylas_kid = 'x_nylas_kid_example' # str | The `private_key_id` from your Service Account JSON file.
    x_nylas_nonce = 'x_nylas_nonce_example' # str | A randomly generated nonce. Each request needs to have a unique nonce. If you try to reuse a nonce, Nylas rejects the request.
    x_nylas_timestamp = 56 # int | The time when you submit your request, in seconds using the Unix timestamp format. This timestamp should fall within a 5-minute window of your real request time. The value must be a whole number.

    try:
        # Delete API key
        api_response = await api_instance.delete_api_key(application_id, api_key_id, x_nylas_signature, x_nylas_kid, x_nylas_nonce, x_nylas_timestamp)
        print("The response of ManageAPIKeysApi->delete_api_key:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling ManageAPIKeysApi->delete_api_key: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **application_id** | **str**| ID of the Nylas application to access. | 
 **api_key_id** | **str**| ID of the API key to access. | 
 **x_nylas_signature** | **str**| A Base64-encoded signature using your private key&#39;s RSA with a 2048-bit key and an SHA-256 hashed string of the path, method, timestamp, nonce, and payload. | 
 **x_nylas_kid** | **str**| The &#x60;private_key_id&#x60; from your Service Account JSON file. | 
 **x_nylas_nonce** | **str**| A randomly generated nonce. Each request needs to have a unique nonce. If you try to reuse a nonce, Nylas rejects the request. | 
 **x_nylas_timestamp** | **int**| The time when you submit your request, in seconds using the Unix timestamp format. This timestamp should fall within a 5-minute window of your real request time. The value must be a whole number. | 

### Return type

[**DeleteApiKey200Response**](DeleteApiKey200Response.md)

### Authorization

No authorization required

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | OK |  -  |
**400** | Bad request. Common causes:  - Nylas couldn&#39;t verify the signature. - The Service Account doesn&#39;t exist, is expired, or doesn&#39;t have the required scope. - The &#x60;name&#x60; or &#x60;expires_in&#x60; value is invalid, or another API key in the application has the same name. - The nonce is invalid. - The API key doesn&#39;t exist. |  -  |
**401** | Unauthorized. Common causes:  - A signature header is missing or malformed. - The &#x60;api_key_id&#x60; in the path is malformed. - Nylas couldn&#39;t parse the JSON request body. |  -  |
**403** | Forbidden. The request includes an &#x60;Authorization&#x60; header with an IAM API key. Authenticate with the signature headers only. |  -  |
**429** | Rate limited. The provider or Nylas throttled the request. If a provider throttles a request and says how long to wait, the &#x60;Retry-After&#x60; header gives that number of seconds. When the header is missing, retry with exponential backoff. See [429 rate limit errors by provider](/docs/api/errors/400-response/#429-rate-limit-errors-by-provider). |  * Retry-After - The number of seconds to wait before retrying, rounded up. Present only when the provider, or Nylas for an Agent Account send, said how long to wait. <br>  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **get_api_key**
> InlineObject6 get_api_key(application_id, api_key_id, x_nylas_signature, x_nylas_kid, x_nylas_nonce, x_nylas_timestamp)

**Synchronous variant:** `get_api_key_sync(...)` — same parameters and return type, but blocks until completion instead of requiring `await`.

Get API key

<div id="admonition-warning">⚠️ <b>Before you can use the Manage API Keys endpoints, you need to <a href="/docs/api/v3/admin/#tag--Manage-API-keys--nylas-service-account">create a Nylas Service Account</a></b>.</div>

Returns the specified API key.

Authenticate with the `X-Nylas-Signature`, `X-Nylas-Kid`, `X-Nylas-Nonce`, and `X-Nylas-Timestamp` headers only. Don't send an `Authorization` header.

### Example


```python
import nylas_python_sdk
from nylas_python_sdk.models.inline_object6 import InlineObject6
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
    api_instance = nylas_python_sdk.ManageAPIKeysApi(api_client)
    application_id = 'application_id_example' # str | ID of the Nylas application to access.
    api_key_id = 'api_key_id_example' # str | ID of the API key to access.
    x_nylas_signature = 'x_nylas_signature_example' # str | A Base64-encoded signature using your private key's RSA with a 2048-bit key and an SHA-256 hashed string of the path, method, timestamp, nonce, and payload.
    x_nylas_kid = 'x_nylas_kid_example' # str | The `private_key_id` from your Service Account JSON file.
    x_nylas_nonce = 'x_nylas_nonce_example' # str | A randomly generated nonce. Each request needs to have a unique nonce. If you try to reuse a nonce, Nylas rejects the request.
    x_nylas_timestamp = 56 # int | The time when you submit your request, in seconds using the Unix timestamp format. This timestamp should fall within a 5-minute window of your real request time. The value must be a whole number.

    try:
        # Get API key
        api_response = await api_instance.get_api_key(application_id, api_key_id, x_nylas_signature, x_nylas_kid, x_nylas_nonce, x_nylas_timestamp)
        print("The response of ManageAPIKeysApi->get_api_key:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling ManageAPIKeysApi->get_api_key: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **application_id** | **str**| ID of the Nylas application to access. | 
 **api_key_id** | **str**| ID of the API key to access. | 
 **x_nylas_signature** | **str**| A Base64-encoded signature using your private key&#39;s RSA with a 2048-bit key and an SHA-256 hashed string of the path, method, timestamp, nonce, and payload. | 
 **x_nylas_kid** | **str**| The &#x60;private_key_id&#x60; from your Service Account JSON file. | 
 **x_nylas_nonce** | **str**| A randomly generated nonce. Each request needs to have a unique nonce. If you try to reuse a nonce, Nylas rejects the request. | 
 **x_nylas_timestamp** | **int**| The time when you submit your request, in seconds using the Unix timestamp format. This timestamp should fall within a 5-minute window of your real request time. The value must be a whole number. | 

### Return type

[**InlineObject6**](InlineObject6.md)

### Authorization

No authorization required

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | OK |  -  |
**400** | Bad request. Common causes:  - Nylas couldn&#39;t verify the signature. - The Service Account doesn&#39;t exist, is expired, or doesn&#39;t have the required scope. - The &#x60;name&#x60; or &#x60;expires_in&#x60; value is invalid, or another API key in the application has the same name. - The nonce is invalid. - The API key doesn&#39;t exist. |  -  |
**401** | Unauthorized. Common causes:  - A signature header is missing or malformed. - The &#x60;api_key_id&#x60; in the path is malformed. - Nylas couldn&#39;t parse the JSON request body. |  -  |
**403** | Forbidden. The request includes an &#x60;Authorization&#x60; header with an IAM API key. Authenticate with the signature headers only. |  -  |
**429** | Rate limited. The provider or Nylas throttled the request. If a provider throttles a request and says how long to wait, the &#x60;Retry-After&#x60; header gives that number of seconds. When the header is missing, retry with exponential backoff. See [429 rate limit errors by provider](/docs/api/errors/400-response/#429-rate-limit-errors-by-provider). |  * Retry-After - The number of seconds to wait before retrying, rounded up. Present only when the provider, or Nylas for an Agent Account send, said how long to wait. <br>  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **get_api_keys**
> InlineObject5 get_api_keys(application_id, x_nylas_signature, x_nylas_kid, x_nylas_nonce, x_nylas_timestamp)

**Synchronous variant:** `get_api_keys_sync(...)` — same parameters and return type, but blocks until completion instead of requiring `await`.

Get all API keys

<div id="admonition-warning">⚠️ <b>Before you can use the Manage API Keys endpoints, you need to <a href="/docs/api/v3/admin/#tag--Manage-API-keys--nylas-service-account">create a Nylas Service Account</a></b>.</div>

Returns a list of API keys associated with the specified Nylas application. The response includes up to 100 keys and isn't paginated. It never includes the secret key value, which Nylas only returns when you create a key.

Authenticate with the `X-Nylas-Signature`, `X-Nylas-Kid`, `X-Nylas-Nonce`, and `X-Nylas-Timestamp` headers only. Don't send an `Authorization` header.

### Example


```python
import nylas_python_sdk
from nylas_python_sdk.models.inline_object5 import InlineObject5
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
    api_instance = nylas_python_sdk.ManageAPIKeysApi(api_client)
    application_id = 'application_id_example' # str | ID of the Nylas application to access.
    x_nylas_signature = 'x_nylas_signature_example' # str | A Base64-encoded signature using your private key's RSA with a 2048-bit key and an SHA-256 hashed string of the path, method, timestamp, nonce, and payload.
    x_nylas_kid = 'x_nylas_kid_example' # str | The `private_key_id` from your Service Account JSON file.
    x_nylas_nonce = 'x_nylas_nonce_example' # str | A randomly generated nonce. Each request needs to have a unique nonce. If you try to reuse a nonce, Nylas rejects the request. For Create API key requests, the nonce must be 16 to 20 characters long.
    x_nylas_timestamp = 56 # int | The time when you submit your request, in seconds using the Unix timestamp format. This timestamp should fall within a 5-minute window of your real request time. The value must be a whole number.

    try:
        # Get all API keys
        api_response = await api_instance.get_api_keys(application_id, x_nylas_signature, x_nylas_kid, x_nylas_nonce, x_nylas_timestamp)
        print("The response of ManageAPIKeysApi->get_api_keys:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling ManageAPIKeysApi->get_api_keys: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **application_id** | **str**| ID of the Nylas application to access. | 
 **x_nylas_signature** | **str**| A Base64-encoded signature using your private key&#39;s RSA with a 2048-bit key and an SHA-256 hashed string of the path, method, timestamp, nonce, and payload. | 
 **x_nylas_kid** | **str**| The &#x60;private_key_id&#x60; from your Service Account JSON file. | 
 **x_nylas_nonce** | **str**| A randomly generated nonce. Each request needs to have a unique nonce. If you try to reuse a nonce, Nylas rejects the request. For Create API key requests, the nonce must be 16 to 20 characters long. | 
 **x_nylas_timestamp** | **int**| The time when you submit your request, in seconds using the Unix timestamp format. This timestamp should fall within a 5-minute window of your real request time. The value must be a whole number. | 

### Return type

[**InlineObject5**](InlineObject5.md)

### Authorization

No authorization required

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | OK |  -  |
**204** | The application has no API keys. Nylas returns no response body. |  -  |
**400** | Bad request. Common causes:  - Nylas couldn&#39;t verify the signature. - The Service Account doesn&#39;t exist, is expired, or doesn&#39;t have the required scope. - The &#x60;name&#x60; or &#x60;expires_in&#x60; value is invalid, or another API key in the application has the same name. - The nonce is invalid. - The API key doesn&#39;t exist. |  -  |
**401** | Unauthorized. Common causes:  - A signature header is missing or malformed. - The &#x60;api_key_id&#x60; in the path is malformed. - Nylas couldn&#39;t parse the JSON request body. |  -  |
**403** | Forbidden. The request includes an &#x60;Authorization&#x60; header with an IAM API key. Authenticate with the signature headers only. |  -  |
**429** | Rate limited. The provider or Nylas throttled the request. If a provider throttles a request and says how long to wait, the &#x60;Retry-After&#x60; header gives that number of seconds. When the header is missing, retry with exponential backoff. See [429 rate limit errors by provider](/docs/api/errors/400-response/#429-rate-limit-errors-by-provider). |  * Retry-After - The number of seconds to wait before retrying, rounded up. Present only when the provider, or Nylas for an Agent Account send, said how long to wait. <br>  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

