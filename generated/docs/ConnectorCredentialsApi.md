# nylas_python_sdk.ConnectorCredentialsApi

All URIs are relative to *https://api.us.nylas.com*

Method | HTTP request | Description
------------- | ------------- | -------------
[**create_credential**](ConnectorCredentialsApi.md#create_credential) | **POST** /v3/connectors/{provider}/creds | Create a credential
[**delete_credential_by_id**](ConnectorCredentialsApi.md#delete_credential_by_id) | **DELETE** /v3/connectors/{provider}/creds/{id} | Delete credential
[**get_credential_all**](ConnectorCredentialsApi.md#get_credential_all) | **GET** /v3/connectors/{provider}/creds | List credentials
[**get_credential_by_id**](ConnectorCredentialsApi.md#get_credential_by_id) | **GET** /v3/connectors/{provider}/creds/{id} | Get credential
[**patch_credential_by_id**](ConnectorCredentialsApi.md#patch_credential_by_id) | **PATCH** /v3/connectors/{provider}/creds/{id} | Update a connector credential


# **create_credential**
> CreateCredential201Response create_credential(provider, create_credential_request)

**Synchronous variant:** `create_credential_sync(...)` — same parameters and return type, but blocks until completion instead of requiring `await`.

Create a credential

Manually create a credential record.

### Example

* Bearer (NYLAS_API_KEY) Authentication (NYLAS_API_KEY):

```python
import nylas_python_sdk
from nylas_python_sdk.models.create_credential201_response import CreateCredential201Response
from nylas_python_sdk.models.create_credential_request import CreateCredentialRequest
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
    api_instance = nylas_python_sdk.ConnectorCredentialsApi(api_client)
    provider = 'google' # str | The connector's provider. Nylas supports credentials for Google, Microsoft, Yahoo, and Zoom connectors.
    create_credential_request = nylas_python_sdk.CreateCredentialRequest() # CreateCredentialRequest | 

    try:
        # Create a credential
        api_response = await api_instance.create_credential(provider, create_credential_request)
        print("The response of ConnectorCredentialsApi->create_credential:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling ConnectorCredentialsApi->create_credential: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **provider** | **str**| The connector&#39;s provider. Nylas supports credentials for Google, Microsoft, Yahoo, and Zoom connectors. | 
 **create_credential_request** | [**CreateCredentialRequest**](CreateCredentialRequest.md)|  | 

### Return type

[**CreateCredential201Response**](CreateCredential201Response.md)

### Authorization

[NYLAS_API_KEY](../README.md#NYLAS_API_KEY)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**201** | The credential is created. |  -  |
**400** | Bad Request |  -  |
**401** | Not Authenticated |  -  |
**403** | Forbidden |  -  |
**404** | Not Found |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **delete_credential_by_id**
> DeleteCredentialById200Response delete_credential_by_id(provider, id)

**Synchronous variant:** `delete_credential_by_id_sync(...)` — same parameters and return type, but blocks until completion instead of requiring `await`.

Delete credential

Deletes the credential with the specified ID. You can't delete a connector's default (active) credential, only a non-default one. Any grants that use the deleted credential stop working right away.

To learn what gets removed and when, see [Deleting resources and data](/docs/dev-guide/platform/deleting-resources/).

### Example

* Bearer (NYLAS_API_KEY) Authentication (NYLAS_API_KEY):

```python
import nylas_python_sdk
from nylas_python_sdk.models.delete_credential_by_id200_response import DeleteCredentialById200Response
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
    api_instance = nylas_python_sdk.ConnectorCredentialsApi(api_client)
    provider = 'google' # str | 
    id = 'e19f8e1a-eb1c-41c0-b6a6-d2e59daf7f47' # str | 

    try:
        # Delete credential
        api_response = await api_instance.delete_credential_by_id(provider, id)
        print("The response of ConnectorCredentialsApi->delete_credential_by_id:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling ConnectorCredentialsApi->delete_credential_by_id: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **provider** | **str**|  | 
 **id** | **str**|  | 

### Return type

[**DeleteCredentialById200Response**](DeleteCredentialById200Response.md)

### Authorization

[NYLAS_API_KEY](../README.md#NYLAS_API_KEY)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | The credential is deleted from the database. |  -  |
**400** | Bad Request |  -  |
**401** | Not Authenticated |  -  |
**403** | Forbidden |  -  |
**404** | Not Found |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **get_credential_all**
> GetCredentialAll200Response get_credential_all(provider, limit=limit, offset=offset)

**Synchronous variant:** `get_credential_all_sync(...)` — same parameters and return type, but blocks until completion instead of requiring `await`.

List credentials

List credentials for the specified provider.

### Example

* Bearer (NYLAS_API_KEY) Authentication (NYLAS_API_KEY):

```python
import nylas_python_sdk
from nylas_python_sdk.models.get_credential_all200_response import GetCredentialAll200Response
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
    api_instance = nylas_python_sdk.ConnectorCredentialsApi(api_client)
    provider = 'google' # str | 
    limit = 10 # int | Limit the number of credentials Nylas returns. (optional) (default to 10)
    offset = 0 # int | Offset the results. (optional) (default to 0)

    try:
        # List credentials
        api_response = await api_instance.get_credential_all(provider, limit=limit, offset=offset)
        print("The response of ConnectorCredentialsApi->get_credential_all:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling ConnectorCredentialsApi->get_credential_all: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **provider** | **str**|  | 
 **limit** | **int**| Limit the number of credentials Nylas returns. | [optional] [default to 10]
 **offset** | **int**| Offset the results. | [optional] [default to 0]

### Return type

[**GetCredentialAll200Response**](GetCredentialAll200Response.md)

### Authorization

[NYLAS_API_KEY](../README.md#NYLAS_API_KEY)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | Returns an array of Credential objects. |  -  |
**400** | Bad Request |  -  |
**401** | Not Authenticated |  -  |
**403** | Forbidden |  -  |
**404** | Not Found |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **get_credential_by_id**
> CreateCredential201Response get_credential_by_id(provider, id)

**Synchronous variant:** `get_credential_by_id_sync(...)` — same parameters and return type, but blocks until completion instead of requiring `await`.

Get credential

Return a credential with the specified ID.

### Example

* Bearer (NYLAS_API_KEY) Authentication (NYLAS_API_KEY):

```python
import nylas_python_sdk
from nylas_python_sdk.models.create_credential201_response import CreateCredential201Response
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
    api_instance = nylas_python_sdk.ConnectorCredentialsApi(api_client)
    provider = 'google' # str | 
    id = 'e19f8e1a-eb1c-41c0-b6a6-d2e59daf7f47' # str | 

    try:
        # Get credential
        api_response = await api_instance.get_credential_by_id(provider, id)
        print("The response of ConnectorCredentialsApi->get_credential_by_id:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling ConnectorCredentialsApi->get_credential_by_id: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **provider** | **str**|  | 
 **id** | **str**|  | 

### Return type

[**CreateCredential201Response**](CreateCredential201Response.md)

### Authorization

[NYLAS_API_KEY](../README.md#NYLAS_API_KEY)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | Returns the credential with the specified ID. |  -  |
**400** | Bad Request |  -  |
**401** | Not Authenticated |  -  |
**403** | Forbidden |  -  |
**404** | Not Found |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **patch_credential_by_id**
> CreateCredential201Response patch_credential_by_id(provider, id, patch_credential_by_id_request)

**Synchronous variant:** `patch_credential_by_id_sync(...)` — same parameters and return type, but blocks until completion instead of requiring `await`.

Update a connector credential

Updates the specified connector credential.

When you make a `PATCH` request, Nylas replaces all data in the nested object with the information
included in your request. For more information, see
[Updating objects](/docs/reference/api/#updating-objects).

### Example

* Bearer (NYLAS_API_KEY) Authentication (NYLAS_API_KEY):

```python
import nylas_python_sdk
from nylas_python_sdk.models.create_credential201_response import CreateCredential201Response
from nylas_python_sdk.models.patch_credential_by_id_request import PatchCredentialByIdRequest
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
    api_instance = nylas_python_sdk.ConnectorCredentialsApi(api_client)
    provider = 'google' # str | The connector's provider. Nylas supports credentials for Google, Microsoft, Yahoo, and Zoom connectors.
    id = 'e19f8e1a-eb1c-41c0-b6a6-d2e59daf7f47' # str | 
    patch_credential_by_id_request = nylas_python_sdk.PatchCredentialByIdRequest() # PatchCredentialByIdRequest | 

    try:
        # Update a connector credential
        api_response = await api_instance.patch_credential_by_id(provider, id, patch_credential_by_id_request)
        print("The response of ConnectorCredentialsApi->patch_credential_by_id:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling ConnectorCredentialsApi->patch_credential_by_id: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **provider** | **str**| The connector&#39;s provider. Nylas supports credentials for Google, Microsoft, Yahoo, and Zoom connectors. | 
 **id** | **str**|  | 
 **patch_credential_by_id_request** | [**PatchCredentialByIdRequest**](PatchCredentialByIdRequest.md)|  | 

### Return type

[**CreateCredential201Response**](CreateCredential201Response.md)

### Authorization

[NYLAS_API_KEY](../README.md#NYLAS_API_KEY)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | Returns the updated credential. |  -  |
**400** | Bad Request |  -  |
**401** | Not Authenticated |  -  |
**403** | Forbidden |  -  |
**404** | Not Found |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

