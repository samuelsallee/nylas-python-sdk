# nylas_python_sdk.ApplicationLevelWorkflowsApi

All URIs are relative to *https://api.us.nylas.com*

Method | HTTP request | Description
------------- | ------------- | -------------
[**create_workflow**](ApplicationLevelWorkflowsApi.md#create_workflow) | **POST** /v3/workflows | Create a workflow
[**delete_workflow**](ApplicationLevelWorkflowsApi.md#delete_workflow) | **DELETE** /v3/workflows/{workflow_id} | Delete a workflow
[**get_workflow**](ApplicationLevelWorkflowsApi.md#get_workflow) | **GET** /v3/workflows/{workflow_id} | Return a workflow
[**list_workflows**](ApplicationLevelWorkflowsApi.md#list_workflows) | **GET** /v3/workflows | Return all workflows
[**update_workflow**](ApplicationLevelWorkflowsApi.md#update_workflow) | **PUT** /v3/workflows/{workflow_id} | Update a workflow


# **create_workflow**
> InlineObject85 create_workflow(create_workflow_request)

**Synchronous variant:** `create_workflow_sync(...)` — same parameters and return type, but blocks until completion instead of requiring `await`.

Create a workflow

Creates an application-level workflow.

<div id="admonition-info">ℹ️ <b>You must have an existing <a href="/docs/reference/api/application-level-templates/">template</a> to create a workflow</b>.</div>

### Example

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

# Configure Bearer authorization (NYLAS_API_KEY): NYLAS_API_KEY
configuration = nylas_python_sdk.Configuration(
    access_token = os.environ["BEARER_TOKEN"]
)

# Enter a context with an instance of the API client
async with nylas_python_sdk.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = nylas_python_sdk.ApplicationLevelWorkflowsApi(api_client)
    create_workflow_request = nylas_python_sdk.CreateWorkflowRequest() # CreateWorkflowRequest | Create workflow request

    try:
        # Create a workflow
        api_response = await api_instance.create_workflow(create_workflow_request)
        print("The response of ApplicationLevelWorkflowsApi->create_workflow:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling ApplicationLevelWorkflowsApi->create_workflow: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **create_workflow_request** | [**CreateWorkflowRequest**](CreateWorkflowRequest.md)| Create workflow request | 

### Return type

[**InlineObject85**](InlineObject85.md)

### Authorization

[NYLAS_API_KEY](../README.md#NYLAS_API_KEY)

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

# **delete_workflow**
> InlineObject39 delete_workflow(workflow_id)

**Synchronous variant:** `delete_workflow_sync(...)` — same parameters and return type, but blocks until completion instead of requiring `await`.

Delete a workflow

Deletes the specified application-level workflow.

### Example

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

# Configure Bearer authorization (NYLAS_API_KEY): NYLAS_API_KEY
configuration = nylas_python_sdk.Configuration(
    access_token = os.environ["BEARER_TOKEN"]
)

# Enter a context with an instance of the API client
async with nylas_python_sdk.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = nylas_python_sdk.ApplicationLevelWorkflowsApi(api_client)
    workflow_id = 'b79c82b2-a51b-4c54-8469-28006a43551a' # str | The ID of the workflow to access.

    try:
        # Delete a workflow
        api_response = await api_instance.delete_workflow(workflow_id)
        print("The response of ApplicationLevelWorkflowsApi->delete_workflow:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling ApplicationLevelWorkflowsApi->delete_workflow: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **workflow_id** | **str**| The ID of the workflow to access. | 

### Return type

[**InlineObject39**](InlineObject39.md)

### Authorization

[NYLAS_API_KEY](../README.md#NYLAS_API_KEY)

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

# **get_workflow**
> InlineObject85 get_workflow(workflow_id)

**Synchronous variant:** `get_workflow_sync(...)` — same parameters and return type, but blocks until completion instead of requiring `await`.

Return a workflow

Returns the specified application-level workflow.

### Example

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

# Configure Bearer authorization (NYLAS_API_KEY): NYLAS_API_KEY
configuration = nylas_python_sdk.Configuration(
    access_token = os.environ["BEARER_TOKEN"]
)

# Enter a context with an instance of the API client
async with nylas_python_sdk.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = nylas_python_sdk.ApplicationLevelWorkflowsApi(api_client)
    workflow_id = 'b79c82b2-a51b-4c54-8469-28006a43551a' # str | The ID of the workflow to access.

    try:
        # Return a workflow
        api_response = await api_instance.get_workflow(workflow_id)
        print("The response of ApplicationLevelWorkflowsApi->get_workflow:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling ApplicationLevelWorkflowsApi->get_workflow: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **workflow_id** | **str**| The ID of the workflow to access. | 

### Return type

[**InlineObject85**](InlineObject85.md)

### Authorization

[NYLAS_API_KEY](../README.md#NYLAS_API_KEY)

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

# **list_workflows**
> InlineObject83 list_workflows(limit=limit, page_token=page_token)

**Synchronous variant:** `list_workflows_sync(...)` — same parameters and return type, but blocks until completion instead of requiring `await`.

Return all workflows

Returns all application-level workflows.

### Example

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

# Configure Bearer authorization (NYLAS_API_KEY): NYLAS_API_KEY
configuration = nylas_python_sdk.Configuration(
    access_token = os.environ["BEARER_TOKEN"]
)

# Enter a context with an instance of the API client
async with nylas_python_sdk.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = nylas_python_sdk.ApplicationLevelWorkflowsApi(api_client)
    limit = 50 # int | The maximum number of objects to return. See [Pagination](/docs/reference/api/#pagination) for more information. (optional) (default to 50)
    page_token = 'page_token_example' # str | An identifier that specifies which page of data to return. You can get this value from the `next_cursor` response field. See [Pagination](/docs/reference/api/#pagination) for more information. (optional)

    try:
        # Return all workflows
        api_response = await api_instance.list_workflows(limit=limit, page_token=page_token)
        print("The response of ApplicationLevelWorkflowsApi->list_workflows:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling ApplicationLevelWorkflowsApi->list_workflows: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **limit** | **int**| The maximum number of objects to return. See [Pagination](/docs/reference/api/#pagination) for more information. | [optional] [default to 50]
 **page_token** | **str**| An identifier that specifies which page of data to return. You can get this value from the &#x60;next_cursor&#x60; response field. See [Pagination](/docs/reference/api/#pagination) for more information. | [optional] 

### Return type

[**InlineObject83**](InlineObject83.md)

### Authorization

[NYLAS_API_KEY](../README.md#NYLAS_API_KEY)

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

# **update_workflow**
> InlineObject85 update_workflow(workflow_id, update_workflow_request)

**Synchronous variant:** `update_workflow_sync(...)` — same parameters and return type, but blocks until completion instead of requiring `await`.

Update a workflow

Updates the specified application-level workflow.

### Example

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

# Configure Bearer authorization (NYLAS_API_KEY): NYLAS_API_KEY
configuration = nylas_python_sdk.Configuration(
    access_token = os.environ["BEARER_TOKEN"]
)

# Enter a context with an instance of the API client
async with nylas_python_sdk.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = nylas_python_sdk.ApplicationLevelWorkflowsApi(api_client)
    workflow_id = 'b79c82b2-a51b-4c54-8469-28006a43551a' # str | The ID of the workflow to access.
    update_workflow_request = nylas_python_sdk.UpdateWorkflowRequest() # UpdateWorkflowRequest | Update workflow request

    try:
        # Update a workflow
        api_response = await api_instance.update_workflow(workflow_id, update_workflow_request)
        print("The response of ApplicationLevelWorkflowsApi->update_workflow:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling ApplicationLevelWorkflowsApi->update_workflow: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **workflow_id** | **str**| The ID of the workflow to access. | 
 **update_workflow_request** | [**UpdateWorkflowRequest**](UpdateWorkflowRequest.md)| Update workflow request | 

### Return type

[**InlineObject85**](InlineObject85.md)

### Authorization

[NYLAS_API_KEY](../README.md#NYLAS_API_KEY)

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

