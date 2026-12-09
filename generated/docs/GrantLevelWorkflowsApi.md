# nylas_python_sdk.GrantLevelWorkflowsApi

All URIs are relative to *https://api.us.nylas.com*

Method | HTTP request | Description
------------- | ------------- | -------------
[**create_grant_workflow**](GrantLevelWorkflowsApi.md#create_grant_workflow) | **POST** /v3/grants/{grant_id}/workflows | Create a workflow
[**delete_grant_workflow**](GrantLevelWorkflowsApi.md#delete_grant_workflow) | **DELETE** /v3/grants/{grant_id}/workflows/{workflow_id} | Delete a workflow
[**get_grant_workflow**](GrantLevelWorkflowsApi.md#get_grant_workflow) | **GET** /v3/grants/{grant_id}/workflows/{workflow_id} | Get a workflow
[**list_grant_workflows**](GrantLevelWorkflowsApi.md#list_grant_workflows) | **GET** /v3/grants/{grant_id}/workflows | Return all workflows
[**update_grant_workflow**](GrantLevelWorkflowsApi.md#update_grant_workflow) | **PUT** /v3/grants/{grant_id}/workflows/{workflow_id} | Update a workflow


# **create_grant_workflow**
> InlineObject85 create_grant_workflow(grant_id, create_workflow_request)

**Synchronous variant:** `create_grant_workflow_sync(...)` — same parameters and return type, but blocks until completion instead of requiring `await`.

Create a workflow

Creates a grant-level workflow.

<div id="admonition-info">ℹ️ <b>You must have an existing <a href="/docs/reference/api/grant-level-templates/">template</a> to create a workflow</b>.</div>

### Example

* Bearer (NYLAS_ACCESS_TOKEN) Authentication (ACCESS_TOKEN):
* Bearer (NYLAS_API_KEY) Authentication (NYLAS_API_KEY):

```python
import nylas_python_sdk
from nylas_python_sdk.models.create_workflow_request import CreateWorkflowRequest
from nylas_python_sdk.models.inline_object85 import InlineObject85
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
    api_instance = nylas_python_sdk.GrantLevelWorkflowsApi(api_client)
    grant_id = '6c45fe5e-0bb6-41b9-9acc-ccb15bfc51eb' # str | ID of the grant to access. Use `/me/` to refer to the grant associated with an access token.
    create_workflow_request = nylas_python_sdk.CreateWorkflowRequest() # CreateWorkflowRequest | Create workflow request

    try:
        # Create a workflow
        api_response = await api_instance.create_grant_workflow(grant_id, create_workflow_request)
        print("The response of GrantLevelWorkflowsApi->create_grant_workflow:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling GrantLevelWorkflowsApi->create_grant_workflow: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **grant_id** | **str**| ID of the grant to access. Use &#x60;/me/&#x60; to refer to the grant associated with an access token. | 
 **create_workflow_request** | [**CreateWorkflowRequest**](CreateWorkflowRequest.md)| Create workflow request | 

### Return type

[**InlineObject85**](InlineObject85.md)

### Authorization

[ACCESS_TOKEN](../README.md#ACCESS_TOKEN), [NYLAS_API_KEY](../README.md#NYLAS_API_KEY)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | Success. Returns workflow. |  -  |
**400** | Error: Bad request |  -  |
**401** | Unauthorized |  -  |
**403** | Forbidden |  -  |
**404** | Error: Not found |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **delete_grant_workflow**
> InlineObject39 delete_grant_workflow(grant_id, workflow_id)

**Synchronous variant:** `delete_grant_workflow_sync(...)` — same parameters and return type, but blocks until completion instead of requiring `await`.

Delete a workflow

Deletes the specified grant-level workflow.

### Example

* Bearer (NYLAS_ACCESS_TOKEN) Authentication (ACCESS_TOKEN):
* Bearer (NYLAS_API_KEY) Authentication (NYLAS_API_KEY):

```python
import nylas_python_sdk
from nylas_python_sdk.models.inline_object39 import InlineObject39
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
    api_instance = nylas_python_sdk.GrantLevelWorkflowsApi(api_client)
    grant_id = '6c45fe5e-0bb6-41b9-9acc-ccb15bfc51eb' # str | ID of the grant to access. Use `/me/` to refer to the grant associated with an access token.
    workflow_id = 'b79c82b2-a51b-4c54-8469-28006a43551a' # str | The ID of the workflow to access.

    try:
        # Delete a workflow
        api_response = await api_instance.delete_grant_workflow(grant_id, workflow_id)
        print("The response of GrantLevelWorkflowsApi->delete_grant_workflow:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling GrantLevelWorkflowsApi->delete_grant_workflow: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **grant_id** | **str**| ID of the grant to access. Use &#x60;/me/&#x60; to refer to the grant associated with an access token. | 
 **workflow_id** | **str**| The ID of the workflow to access. | 

### Return type

[**InlineObject39**](InlineObject39.md)

### Authorization

[ACCESS_TOKEN](../README.md#ACCESS_TOKEN), [NYLAS_API_KEY](../README.md#NYLAS_API_KEY)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | Success: Object deleted |  -  |
**401** | Unauthorized |  -  |
**403** | Forbidden |  -  |
**404** | Error: Not found |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **get_grant_workflow**
> InlineObject85 get_grant_workflow(grant_id, workflow_id)

**Synchronous variant:** `get_grant_workflow_sync(...)` — same parameters and return type, but blocks until completion instead of requiring `await`.

Get a workflow

Returns the specified grant-level workflow.

### Example

* Bearer (NYLAS_ACCESS_TOKEN) Authentication (ACCESS_TOKEN):
* Bearer (NYLAS_API_KEY) Authentication (NYLAS_API_KEY):

```python
import nylas_python_sdk
from nylas_python_sdk.models.inline_object85 import InlineObject85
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
    api_instance = nylas_python_sdk.GrantLevelWorkflowsApi(api_client)
    grant_id = '6c45fe5e-0bb6-41b9-9acc-ccb15bfc51eb' # str | ID of the grant to access. Use `/me/` to refer to the grant associated with an access token.
    workflow_id = 'b79c82b2-a51b-4c54-8469-28006a43551a' # str | The ID of the workflow to access.

    try:
        # Get a workflow
        api_response = await api_instance.get_grant_workflow(grant_id, workflow_id)
        print("The response of GrantLevelWorkflowsApi->get_grant_workflow:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling GrantLevelWorkflowsApi->get_grant_workflow: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **grant_id** | **str**| ID of the grant to access. Use &#x60;/me/&#x60; to refer to the grant associated with an access token. | 
 **workflow_id** | **str**| The ID of the workflow to access. | 

### Return type

[**InlineObject85**](InlineObject85.md)

### Authorization

[ACCESS_TOKEN](../README.md#ACCESS_TOKEN), [NYLAS_API_KEY](../README.md#NYLAS_API_KEY)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | Success. Returns workflow. |  -  |
**401** | Unauthorized |  -  |
**403** | Forbidden |  -  |
**404** | Error: Not found |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **list_grant_workflows**
> InlineObject83 list_grant_workflows(grant_id, limit=limit, page_token=page_token)

**Synchronous variant:** `list_grant_workflows_sync(...)` — same parameters and return type, but blocks until completion instead of requiring `await`.

Return all workflows

Returns all grant-level workflows for the specified grant.

### Example

* Bearer (NYLAS_ACCESS_TOKEN) Authentication (ACCESS_TOKEN):
* Bearer (NYLAS_API_KEY) Authentication (NYLAS_API_KEY):

```python
import nylas_python_sdk
from nylas_python_sdk.models.inline_object83 import InlineObject83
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
    api_instance = nylas_python_sdk.GrantLevelWorkflowsApi(api_client)
    grant_id = '6c45fe5e-0bb6-41b9-9acc-ccb15bfc51eb' # str | ID of the grant to access. Use `/me/` to refer to the grant associated with an access token.
    limit = 50 # int | The maximum number of objects to return. See [Pagination](/docs/reference/api/#pagination) for more information. (optional) (default to 50)
    page_token = 'page_token_example' # str | An identifier that specifies which page of data to return. You can get this value from the `next_cursor` response field. See [Pagination](/docs/reference/api/#pagination) for more information. (optional)

    try:
        # Return all workflows
        api_response = await api_instance.list_grant_workflows(grant_id, limit=limit, page_token=page_token)
        print("The response of GrantLevelWorkflowsApi->list_grant_workflows:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling GrantLevelWorkflowsApi->list_grant_workflows: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **grant_id** | **str**| ID of the grant to access. Use &#x60;/me/&#x60; to refer to the grant associated with an access token. | 
 **limit** | **int**| The maximum number of objects to return. See [Pagination](/docs/reference/api/#pagination) for more information. | [optional] [default to 50]
 **page_token** | **str**| An identifier that specifies which page of data to return. You can get this value from the &#x60;next_cursor&#x60; response field. See [Pagination](/docs/reference/api/#pagination) for more information. | [optional] 

### Return type

[**InlineObject83**](InlineObject83.md)

### Authorization

[ACCESS_TOKEN](../README.md#ACCESS_TOKEN), [NYLAS_API_KEY](../README.md#NYLAS_API_KEY)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | Success. Returns list of workflows. |  -  |
**400** | Error: Bad request |  -  |
**401** | Unauthorized |  -  |
**403** | Forbidden |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **update_grant_workflow**
> InlineObject85 update_grant_workflow(grant_id, workflow_id, update_workflow_request)

**Synchronous variant:** `update_grant_workflow_sync(...)` — same parameters and return type, but blocks until completion instead of requiring `await`.

Update a workflow

Updates the specified grant-level workflow.

### Example

* Bearer (NYLAS_ACCESS_TOKEN) Authentication (ACCESS_TOKEN):
* Bearer (NYLAS_API_KEY) Authentication (NYLAS_API_KEY):

```python
import nylas_python_sdk
from nylas_python_sdk.models.inline_object85 import InlineObject85
from nylas_python_sdk.models.update_workflow_request import UpdateWorkflowRequest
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
    api_instance = nylas_python_sdk.GrantLevelWorkflowsApi(api_client)
    grant_id = '6c45fe5e-0bb6-41b9-9acc-ccb15bfc51eb' # str | ID of the grant to access. Use `/me/` to refer to the grant associated with an access token.
    workflow_id = 'b79c82b2-a51b-4c54-8469-28006a43551a' # str | The ID of the workflow to access.
    update_workflow_request = nylas_python_sdk.UpdateWorkflowRequest() # UpdateWorkflowRequest | Update workflow request

    try:
        # Update a workflow
        api_response = await api_instance.update_grant_workflow(grant_id, workflow_id, update_workflow_request)
        print("The response of GrantLevelWorkflowsApi->update_grant_workflow:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling GrantLevelWorkflowsApi->update_grant_workflow: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **grant_id** | **str**| ID of the grant to access. Use &#x60;/me/&#x60; to refer to the grant associated with an access token. | 
 **workflow_id** | **str**| The ID of the workflow to access. | 
 **update_workflow_request** | [**UpdateWorkflowRequest**](UpdateWorkflowRequest.md)| Update workflow request | 

### Return type

[**InlineObject85**](InlineObject85.md)

### Authorization

[ACCESS_TOKEN](../README.md#ACCESS_TOKEN), [NYLAS_API_KEY](../README.md#NYLAS_API_KEY)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | Success. Returns workflow. |  -  |
**400** | Error: Bad request |  -  |
**401** | Unauthorized |  -  |
**403** | Forbidden |  -  |
**404** | Error: Not found |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

