# nylas_python_sdk.IAMCredentialsApi

All URIs are relative to *https://api.us.nylas.com*

Method | HTTP request | Description
------------- | ------------- | -------------
[**create_iam_credential**](IAMCredentialsApi.md#create_iam_credential) | **POST** /v3/iam/principals/{principal_id}/credentials | Create IAM credential
[**delete_iam_credential**](IAMCredentialsApi.md#delete_iam_credential) | **DELETE** /v3/iam/principals/{principal_id}/credentials/{credential_id} | Delete IAM credential
[**get_iam_credential**](IAMCredentialsApi.md#get_iam_credential) | **GET** /v3/iam/principals/{principal_id}/credentials/{credential_id} | Get IAM credential
[**list_iam_credentials**](IAMCredentialsApi.md#list_iam_credentials) | **GET** /v3/iam/principals/{principal_id}/credentials | List IAM credentials
[**update_iam_credential**](IAMCredentialsApi.md#update_iam_credential) | **PATCH** /v3/iam/principals/{principal_id}/credentials/{credential_id} | Update IAM credential


# **create_iam_credential**
> CreateIamCredential200Response create_iam_credential(principal_id, credential_create)

**Synchronous variant:** `create_iam_credential_sync(...)` — same parameters and return type, but blocks until completion instead of requiring `await`.

Create IAM credential

Creates an API key for an active principal.

`name` and `expires_at` are required. `expires_at` must be in the future and no more than 10 years ahead.

This response is the only time Nylas returns the key's secret, so store it securely. Nylas rejects unknown fields and null values.

### Example

* Bearer (IAM API key) Authentication (IAM_API_KEY):

```python
import nylas_python_sdk
from nylas_python_sdk.models.create_iam_credential200_response import CreateIamCredential200Response
from nylas_python_sdk.models.credential_create import CredentialCreate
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

# Configure Bearer authorization (IAM API key): IAM_API_KEY
configuration = nylas_python_sdk.Configuration(
    access_token = os.environ["BEARER_TOKEN"]
)

# Enter a context with an instance of the API client
async with nylas_python_sdk.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = nylas_python_sdk.IAMCredentialsApi(api_client)
    principal_id = 'principal_id_example' # str | The principal's ID.
    credential_create = nylas_python_sdk.CredentialCreate() # CredentialCreate | 

    try:
        # Create IAM credential
        api_response = await api_instance.create_iam_credential(principal_id, credential_create)
        print("The response of IAMCredentialsApi->create_iam_credential:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling IAMCredentialsApi->create_iam_credential: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **principal_id** | **str**| The principal&#39;s ID. | 
 **credential_create** | [**CredentialCreate**](CredentialCreate.md)|  | 

### Return type

[**CreateIamCredential200Response**](CreateIamCredential200Response.md)

### Authorization

[IAM_API_KEY](../README.md#IAM_API_KEY)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | OK |  -  |
**400** | The request is invalid, or the organization has reached its quota. |  -  |
**401** | The API key is invalid, disabled, deleted, or expired. |  -  |
**403** | The API key&#39;s principal is missing the required permission or an Organization binding. |  -  |
**404** | The principal or API key doesn&#39;t exist in your organization. |  -  |
**409** | The change conflicts with the principal&#39;s or API key&#39;s current state. |  -  |
**429** | Too many requests |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **delete_iam_credential**
> DeleteIamPrincipal200Response delete_iam_credential(principal_id, credential_id)

**Synchronous variant:** `delete_iam_credential_sync(...)` — same parameters and return type, but blocks until completion instead of requiring `await`.

Delete IAM credential

Permanently deletes an API key.

The key stops working immediately. The response contains only `request_id`.

### Example

* Bearer (IAM API key) Authentication (IAM_API_KEY):

```python
import nylas_python_sdk
from nylas_python_sdk.models.delete_iam_principal200_response import DeleteIamPrincipal200Response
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

# Configure Bearer authorization (IAM API key): IAM_API_KEY
configuration = nylas_python_sdk.Configuration(
    access_token = os.environ["BEARER_TOKEN"]
)

# Enter a context with an instance of the API client
async with nylas_python_sdk.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = nylas_python_sdk.IAMCredentialsApi(api_client)
    principal_id = 'principal_id_example' # str | The principal's ID.
    credential_id = 'credential_id_example' # str | The API key's ID.

    try:
        # Delete IAM credential
        api_response = await api_instance.delete_iam_credential(principal_id, credential_id)
        print("The response of IAMCredentialsApi->delete_iam_credential:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling IAMCredentialsApi->delete_iam_credential: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **principal_id** | **str**| The principal&#39;s ID. | 
 **credential_id** | **str**| The API key&#39;s ID. | 

### Return type

[**DeleteIamPrincipal200Response**](DeleteIamPrincipal200Response.md)

### Authorization

[IAM_API_KEY](../README.md#IAM_API_KEY)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | OK |  -  |
**400** | The request is invalid, or the organization has reached its quota. |  -  |
**401** | The API key is invalid, disabled, deleted, or expired. |  -  |
**403** | The API key&#39;s principal is missing the required permission or an Organization binding. |  -  |
**404** | The principal or API key doesn&#39;t exist in your organization. |  -  |
**409** | The change conflicts with the principal&#39;s or API key&#39;s current state. |  -  |
**429** | Too many requests |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **get_iam_credential**
> GetIamCredential200Response get_iam_credential(principal_id, credential_id)

**Synchronous variant:** `get_iam_credential_sync(...)` — same parameters and return type, but blocks until completion instead of requiring `await`.

Get IAM credential

Returns an API key's details.

The response never includes the key's secret.

### Example

* Bearer (IAM API key) Authentication (IAM_API_KEY):

```python
import nylas_python_sdk
from nylas_python_sdk.models.get_iam_credential200_response import GetIamCredential200Response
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

# Configure Bearer authorization (IAM API key): IAM_API_KEY
configuration = nylas_python_sdk.Configuration(
    access_token = os.environ["BEARER_TOKEN"]
)

# Enter a context with an instance of the API client
async with nylas_python_sdk.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = nylas_python_sdk.IAMCredentialsApi(api_client)
    principal_id = 'principal_id_example' # str | The principal's ID.
    credential_id = 'credential_id_example' # str | The API key's ID.

    try:
        # Get IAM credential
        api_response = await api_instance.get_iam_credential(principal_id, credential_id)
        print("The response of IAMCredentialsApi->get_iam_credential:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling IAMCredentialsApi->get_iam_credential: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **principal_id** | **str**| The principal&#39;s ID. | 
 **credential_id** | **str**| The API key&#39;s ID. | 

### Return type

[**GetIamCredential200Response**](GetIamCredential200Response.md)

### Authorization

[IAM_API_KEY](../README.md#IAM_API_KEY)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | OK |  -  |
**400** | The request is invalid, or the organization has reached its quota. |  -  |
**401** | The API key is invalid, disabled, deleted, or expired. |  -  |
**403** | The API key&#39;s principal is missing the required permission or an Organization binding. |  -  |
**404** | The principal or API key doesn&#39;t exist in your organization. |  -  |
**409** | The change conflicts with the principal&#39;s or API key&#39;s current state. |  -  |
**429** | Too many requests |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **list_iam_credentials**
> ListIamCredentials200Response list_iam_credentials(principal_id, limit=limit, page_token=page_token)

**Synchronous variant:** `list_iam_credentials_sync(...)` — same parameters and return type, but blocks until completion instead of requiring `await`.

List IAM credentials

Lists a principal's API keys.

The response never includes a key's secret. To get the next page, pass `next_cursor` as `page_token`. When a response doesn't include `next_cursor`, there are no more results.

### Example

* Bearer (IAM API key) Authentication (IAM_API_KEY):

```python
import nylas_python_sdk
from nylas_python_sdk.models.list_iam_credentials200_response import ListIamCredentials200Response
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

# Configure Bearer authorization (IAM API key): IAM_API_KEY
configuration = nylas_python_sdk.Configuration(
    access_token = os.environ["BEARER_TOKEN"]
)

# Enter a context with an instance of the API client
async with nylas_python_sdk.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = nylas_python_sdk.IAMCredentialsApi(api_client)
    principal_id = 'principal_id_example' # str | The principal's ID.
    limit = 50 # int | The maximum number of results per page. (optional) (default to 50)
    page_token = 'page_token_example' # str | The `next_cursor` value from the previous response. (optional)

    try:
        # List IAM credentials
        api_response = await api_instance.list_iam_credentials(principal_id, limit=limit, page_token=page_token)
        print("The response of IAMCredentialsApi->list_iam_credentials:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling IAMCredentialsApi->list_iam_credentials: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **principal_id** | **str**| The principal&#39;s ID. | 
 **limit** | **int**| The maximum number of results per page. | [optional] [default to 50]
 **page_token** | **str**| The &#x60;next_cursor&#x60; value from the previous response. | [optional] 

### Return type

[**ListIamCredentials200Response**](ListIamCredentials200Response.md)

### Authorization

[IAM_API_KEY](../README.md#IAM_API_KEY)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | OK |  -  |
**400** | The request is invalid, or the organization has reached its quota. |  -  |
**401** | The API key is invalid, disabled, deleted, or expired. |  -  |
**403** | The API key&#39;s principal is missing the required permission or an Organization binding. |  -  |
**404** | The principal or API key doesn&#39;t exist in your organization. |  -  |
**409** | The change conflicts with the principal&#39;s or API key&#39;s current state. |  -  |
**429** | Too many requests |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **update_iam_credential**
> GetIamCredential200Response update_iam_credential(principal_id, credential_id, credential_update)

**Synchronous variant:** `update_iam_credential_sync(...)` — same parameters and return type, but blocks until completion instead of requiring `await`.

Update IAM credential

Updates an API key's `name` or `status`.

Fields you leave out stay the same. You can't change a key's expiration, type, principal, or secret. You can't reactivate a key while its principal is disabled. Nylas rejects empty bodies, null values, and unknown fields.

### Example

* Bearer (IAM API key) Authentication (IAM_API_KEY):

```python
import nylas_python_sdk
from nylas_python_sdk.models.credential_update import CredentialUpdate
from nylas_python_sdk.models.get_iam_credential200_response import GetIamCredential200Response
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

# Configure Bearer authorization (IAM API key): IAM_API_KEY
configuration = nylas_python_sdk.Configuration(
    access_token = os.environ["BEARER_TOKEN"]
)

# Enter a context with an instance of the API client
async with nylas_python_sdk.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = nylas_python_sdk.IAMCredentialsApi(api_client)
    principal_id = 'principal_id_example' # str | The principal's ID.
    credential_id = 'credential_id_example' # str | The API key's ID.
    credential_update = nylas_python_sdk.CredentialUpdate() # CredentialUpdate | 

    try:
        # Update IAM credential
        api_response = await api_instance.update_iam_credential(principal_id, credential_id, credential_update)
        print("The response of IAMCredentialsApi->update_iam_credential:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling IAMCredentialsApi->update_iam_credential: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **principal_id** | **str**| The principal&#39;s ID. | 
 **credential_id** | **str**| The API key&#39;s ID. | 
 **credential_update** | [**CredentialUpdate**](CredentialUpdate.md)|  | 

### Return type

[**GetIamCredential200Response**](GetIamCredential200Response.md)

### Authorization

[IAM_API_KEY](../README.md#IAM_API_KEY)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | OK |  -  |
**400** | The request is invalid, or the organization has reached its quota. |  -  |
**401** | The API key is invalid, disabled, deleted, or expired. |  -  |
**403** | The API key&#39;s principal is missing the required permission or an Organization binding. |  -  |
**404** | The principal or API key doesn&#39;t exist in your organization. |  -  |
**409** | The change conflicts with the principal&#39;s or API key&#39;s current state. |  -  |
**429** | Too many requests |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

