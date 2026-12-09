# nylas_python_sdk.IAMPrincipalsApi

All URIs are relative to *https://api.us.nylas.com*

Method | HTTP request | Description
------------- | ------------- | -------------
[**create_iam_principal**](IAMPrincipalsApi.md#create_iam_principal) | **POST** /v3/iam/principals | Create IAM principal
[**delete_iam_principal**](IAMPrincipalsApi.md#delete_iam_principal) | **DELETE** /v3/iam/principals/{principal_id} | Delete IAM principal
[**get_iam_principal**](IAMPrincipalsApi.md#get_iam_principal) | **GET** /v3/iam/principals/{principal_id} | Get IAM principal
[**list_iam_principals**](IAMPrincipalsApi.md#list_iam_principals) | **GET** /v3/iam/principals | List IAM principals
[**update_iam_principal**](IAMPrincipalsApi.md#update_iam_principal) | **PATCH** /v3/iam/principals/{principal_id} | Update IAM principal


# **create_iam_principal**
> CreateIamPrincipal200Response create_iam_principal(principal_create)

**Synchronous variant:** `create_iam_principal_sync(...)` — same parameters and return type, but blocks until completion instead of requiring `await`.

Create IAM principal

Creates a principal with one resource binding.

Nylas sets the organization from your API key, so don't send `organization_id`. Nylas rejects unknown fields and null values.

### Example

* Bearer (IAM API key) Authentication (IAM_API_KEY):

```python
import nylas_python_sdk
from nylas_python_sdk.models.create_iam_principal200_response import CreateIamPrincipal200Response
from nylas_python_sdk.models.principal_create import PrincipalCreate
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
    api_instance = nylas_python_sdk.IAMPrincipalsApi(api_client)
    principal_create = nylas_python_sdk.PrincipalCreate() # PrincipalCreate | 

    try:
        # Create IAM principal
        api_response = await api_instance.create_iam_principal(principal_create)
        print("The response of IAMPrincipalsApi->create_iam_principal:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling IAMPrincipalsApi->create_iam_principal: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **principal_create** | [**PrincipalCreate**](PrincipalCreate.md)|  | 

### Return type

[**CreateIamPrincipal200Response**](CreateIamPrincipal200Response.md)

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

# **delete_iam_principal**
> DeleteIamPrincipal200Response delete_iam_principal(principal_id)

**Synchronous variant:** `delete_iam_principal_sync(...)` — same parameters and return type, but blocks until completion instead of requiring `await`.

Delete IAM principal

Permanently deletes a principal and all of its API keys.

You can't delete the last active Organization-bound IAM Admin. The response contains only `request_id`.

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
    api_instance = nylas_python_sdk.IAMPrincipalsApi(api_client)
    principal_id = 'principal_id_example' # str | The principal's ID.

    try:
        # Delete IAM principal
        api_response = await api_instance.delete_iam_principal(principal_id)
        print("The response of IAMPrincipalsApi->delete_iam_principal:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling IAMPrincipalsApi->delete_iam_principal: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **principal_id** | **str**| The principal&#39;s ID. | 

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

# **get_iam_principal**
> CreateIamPrincipal200Response get_iam_principal(principal_id)

**Synchronous variant:** `get_iam_principal_sync(...)` — same parameters and return type, but blocks until completion instead of requiring `await`.

Get IAM principal

Returns a principal's details.

### Example

* Bearer (IAM API key) Authentication (IAM_API_KEY):

```python
import nylas_python_sdk
from nylas_python_sdk.models.create_iam_principal200_response import CreateIamPrincipal200Response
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
    api_instance = nylas_python_sdk.IAMPrincipalsApi(api_client)
    principal_id = 'principal_id_example' # str | The principal's ID.

    try:
        # Get IAM principal
        api_response = await api_instance.get_iam_principal(principal_id)
        print("The response of IAMPrincipalsApi->get_iam_principal:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling IAMPrincipalsApi->get_iam_principal: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **principal_id** | **str**| The principal&#39;s ID. | 

### Return type

[**CreateIamPrincipal200Response**](CreateIamPrincipal200Response.md)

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

# **list_iam_principals**
> ListIamPrincipals200Response list_iam_principals(limit=limit, page_token=page_token, resource_binding_type=resource_binding_type, resource_binding_id=resource_binding_id)

**Synchronous variant:** `list_iam_principals_sync(...)` — same parameters and return type, but blocks until completion instead of requiring `await`.

List IAM principals

Lists the principals in your organization.

To get the next page, pass `next_cursor` as `page_token`. When a response doesn't include `next_cursor`, there are no more results.

### Example

* Bearer (IAM API key) Authentication (IAM_API_KEY):

```python
import nylas_python_sdk
from nylas_python_sdk.models.list_iam_principals200_response import ListIamPrincipals200Response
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
    api_instance = nylas_python_sdk.IAMPrincipalsApi(api_client)
    limit = 50 # int | The maximum number of results per page. (optional) (default to 50)
    page_token = 'page_token_example' # str | The `next_cursor` value from the previous response. If the value isn't a valid cursor, Nylas returns the first page. (optional)
    resource_binding_type = 'resource_binding_type_example' # str | Filter by binding type. Must be supplied with resource_binding_id. (optional)
    resource_binding_id = 'resource_binding_id_example' # str | Filter by binding ID. Must be supplied with resource_binding_type. (optional)

    try:
        # List IAM principals
        api_response = await api_instance.list_iam_principals(limit=limit, page_token=page_token, resource_binding_type=resource_binding_type, resource_binding_id=resource_binding_id)
        print("The response of IAMPrincipalsApi->list_iam_principals:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling IAMPrincipalsApi->list_iam_principals: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **limit** | **int**| The maximum number of results per page. | [optional] [default to 50]
 **page_token** | **str**| The &#x60;next_cursor&#x60; value from the previous response. If the value isn&#39;t a valid cursor, Nylas returns the first page. | [optional] 
 **resource_binding_type** | **str**| Filter by binding type. Must be supplied with resource_binding_id. | [optional] 
 **resource_binding_id** | **str**| Filter by binding ID. Must be supplied with resource_binding_type. | [optional] 

### Return type

[**ListIamPrincipals200Response**](ListIamPrincipals200Response.md)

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

# **update_iam_principal**
> CreateIamPrincipal200Response update_iam_principal(principal_id, principal_update)

**Synchronous variant:** `update_iam_principal_sync(...)` — same parameters and return type, but blocks until completion instead of requiring `await`.

Update IAM principal

Updates a principal.

Each field you send replaces its current value, and fields you leave out stay the same. An empty `roles` or `direct_permissions` array removes all of them. An empty `description` removes the description. `resource_binding` replaces the principal's binding.

Nylas rejects empty bodies, null values, unknown fields, and add or remove payloads.

If the principal has active API keys, a binding other than Organization must resolve to exactly one application. A change that breaks this rule returns `409`. You can't delete, disable, or remove the binding or role from the last active Organization-bound IAM Admin.

### Example

* Bearer (IAM API key) Authentication (IAM_API_KEY):

```python
import nylas_python_sdk
from nylas_python_sdk.models.create_iam_principal200_response import CreateIamPrincipal200Response
from nylas_python_sdk.models.principal_update import PrincipalUpdate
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
    api_instance = nylas_python_sdk.IAMPrincipalsApi(api_client)
    principal_id = 'principal_id_example' # str | The principal's ID.
    principal_update = nylas_python_sdk.PrincipalUpdate() # PrincipalUpdate | 

    try:
        # Update IAM principal
        api_response = await api_instance.update_iam_principal(principal_id, principal_update)
        print("The response of IAMPrincipalsApi->update_iam_principal:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling IAMPrincipalsApi->update_iam_principal: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **principal_id** | **str**| The principal&#39;s ID. | 
 **principal_update** | [**PrincipalUpdate**](PrincipalUpdate.md)|  | 

### Return type

[**CreateIamPrincipal200Response**](CreateIamPrincipal200Response.md)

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

