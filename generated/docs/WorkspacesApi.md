# nylas_python_sdk.WorkspacesApi

All URIs are relative to *https://api.us.nylas.com*

Method | HTTP request | Description
------------- | ------------- | -------------
[**autogroup_workspace**](WorkspacesApi.md#autogroup_workspace) | **POST** /v3/workspaces/auto-group | Auto-group grants
[**create_workspace**](WorkspacesApi.md#create_workspace) | **POST** /v3/workspaces | Create a workspace
[**delete_workspace**](WorkspacesApi.md#delete_workspace) | **DELETE** /v3/workspaces/{workspace_id} | Delete a workspace
[**get_all_workspaces**](WorkspacesApi.md#get_all_workspaces) | **GET** /v3/workspaces | Return all workspaces
[**get_workspace**](WorkspacesApi.md#get_workspace) | **GET** /v3/workspaces/{workspace_id} | Return a workspace
[**manually_assign_workspace**](WorkspacesApi.md#manually_assign_workspace) | **POST** /v3/workspaces/{workspace_id}/manual-assign | Update workspace assignments
[**update_workspace**](WorkspacesApi.md#update_workspace) | **PATCH** /v3/workspaces/{workspace_id} | Update a workspace


# **autogroup_workspace**
> AutogroupWorkspace200Response autogroup_workspace(autogroup_workspace_request=autogroup_workspace_request)

**Synchronous variant:** `autogroup_workspace_sync(...)` — same parameters and return type, but blocks until completion instead of requiring `await`.

Auto-group grants

Starts a background job that sorts grants into workspaces by email domain, depending on the
filters set. The job considers only grants that aren't in a workspace yet. If you don't set any
filters, Nylas considers all unassigned grants in the application.

If no workspace exists for a grant's domain, the job creates one with `auto_group` set to `true`
and a generated name.

You can make one request to this endpoint per minute for each application. Nylas returns a `429`
error with a `Retry-After` header if you make another request before then.

### Example

* Bearer (NYLAS_API_KEY) Authentication (NYLAS_API_KEY):

```python
import nylas_python_sdk
from nylas_python_sdk.models.autogroup_workspace200_response import AutogroupWorkspace200Response
from nylas_python_sdk.models.autogroup_workspace_request import AutogroupWorkspaceRequest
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
    api_instance = nylas_python_sdk.WorkspacesApi(api_client)
    autogroup_workspace_request = nylas_python_sdk.AutogroupWorkspaceRequest() # AutogroupWorkspaceRequest |  (optional)

    try:
        # Auto-group grants
        api_response = await api_instance.autogroup_workspace(autogroup_workspace_request=autogroup_workspace_request)
        print("The response of WorkspacesApi->autogroup_workspace:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling WorkspacesApi->autogroup_workspace: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **autogroup_workspace_request** | [**AutogroupWorkspaceRequest**](AutogroupWorkspaceRequest.md)|  | [optional] 

### Return type

[**AutogroupWorkspace200Response**](AutogroupWorkspace200Response.md)

### Authorization

[NYLAS_API_KEY](../README.md#NYLAS_API_KEY)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | Success. Returns a information about automatic grouping job. |  -  |
**400** | Error: Bad request. The request body is malformed, or Nylas couldn&#39;t start the job. |  -  |
**401** | Error: Not authenticated |  -  |
**403** | Error: Forbidden. The API key doesn&#39;t have the permission that the request requires. |  -  |
**429** | Error: Too many requests. You can make one auto-group request per minute for each application. The &#x60;Retry-After&#x60; header shows how long to wait. |  * Retry-After - The number of seconds to wait before you make another request. <br>  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **create_workspace**
> CreateWorkspace200Response create_workspace(create_workspace_request)

**Synchronous variant:** `create_workspace_sync(...)` — same parameters and return type, but blocks until completion instead of requiring `await`.

Create a workspace

Creates a workspace. Only `name` is required. Omit `domain` to create a workspace that holds
only the grants you assign to it. Those grants can have any email domain.

### Example

* Bearer (NYLAS_API_KEY) Authentication (NYLAS_API_KEY):

```python
import nylas_python_sdk
from nylas_python_sdk.models.create_workspace200_response import CreateWorkspace200Response
from nylas_python_sdk.models.create_workspace_request import CreateWorkspaceRequest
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
    api_instance = nylas_python_sdk.WorkspacesApi(api_client)
    create_workspace_request = nylas_python_sdk.CreateWorkspaceRequest() # CreateWorkspaceRequest | 

    try:
        # Create a workspace
        api_response = await api_instance.create_workspace(create_workspace_request)
        print("The response of WorkspacesApi->create_workspace:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling WorkspacesApi->create_workspace: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **create_workspace_request** | [**CreateWorkspaceRequest**](CreateWorkspaceRequest.md)|  | 

### Return type

[**CreateWorkspace200Response**](CreateWorkspace200Response.md)

### Authorization

[NYLAS_API_KEY](../README.md#NYLAS_API_KEY)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | Success. Returns new Workspace object. |  -  |
**400** | Error: Bad request. For example, the request body was invalid, or a workspace already exists for the application and domain. |  -  |
**401** | Error: Not authenticated |  -  |
**403** | Error: Forbidden. The API key doesn&#39;t have the permission that the request requires. |  -  |
**404** | Error: Not found |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **delete_workspace**
> DeleteBookingsId200Response delete_workspace(workspace_id)

**Synchronous variant:** `delete_workspace_sync(...)` — same parameters and return type, but blocks until completion instead of requiring `await`.

Delete a workspace

Deletes the specified workspace. You can't delete the application's default workspace. The workspace's grants keep working and move to the default workspace, or become unassigned if there isn't one.

To learn what gets removed and when, see [Deleting resources and data](/docs/dev-guide/platform/deleting-resources/).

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
    api_instance = nylas_python_sdk.WorkspacesApi(api_client)
    workspace_id = '123e4567-e89b-12d3-a456-426614174000' # str | ID of the workspace to access.

    try:
        # Delete a workspace
        api_response = await api_instance.delete_workspace(workspace_id)
        print("The response of WorkspacesApi->delete_workspace:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling WorkspacesApi->delete_workspace: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **workspace_id** | **str**| ID of the workspace to access. | 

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
**400** | Error: Bad request. The workspace is the application&#39;s default workspace, which can&#39;t be deleted. |  -  |
**401** | Error: Not authenticated |  -  |
**403** | Error: Forbidden. The API key doesn&#39;t have the permission that the request requires. |  -  |
**404** | Error: Not found |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **get_all_workspaces**
> GetAllWorkspaces200Response get_all_workspaces()

**Synchronous variant:** `get_all_workspaces_sync(...)` — same parameters and return type, but blocks until completion instead of requiring `await`.

Return all workspaces

Returns all workspaces in your Nylas application. The application queried is determined based on
the API key you use to authorize your request.

### Example

* Bearer (NYLAS_API_KEY) Authentication (NYLAS_API_KEY):

```python
import nylas_python_sdk
from nylas_python_sdk.models.get_all_workspaces200_response import GetAllWorkspaces200Response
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
    api_instance = nylas_python_sdk.WorkspacesApi(api_client)

    try:
        # Return all workspaces
        api_response = await api_instance.get_all_workspaces()
        print("The response of WorkspacesApi->get_all_workspaces:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling WorkspacesApi->get_all_workspaces: %s\n" % e)
```



### Parameters

This endpoint does not need any parameter.

### Return type

[**GetAllWorkspaces200Response**](GetAllWorkspaces200Response.md)

### Authorization

[NYLAS_API_KEY](../README.md#NYLAS_API_KEY)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | Success. Returns a list of Workspace objects. |  -  |
**401** | Error: Not authenticated |  -  |
**403** | Error: Forbidden. The API key doesn&#39;t have the permission that the request requires. |  -  |
**404** | Error: Not found |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **get_workspace**
> CreateWorkspace200Response get_workspace(workspace_id)

**Synchronous variant:** `get_workspace_sync(...)` — same parameters and return type, but blocks until completion instead of requiring `await`.

Return a workspace

Returns the specified workspace. You can use the workspace's `domain` in place of the workspace ID.

### Example

* Bearer (NYLAS_API_KEY) Authentication (NYLAS_API_KEY):

```python
import nylas_python_sdk
from nylas_python_sdk.models.create_workspace200_response import CreateWorkspace200Response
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
    api_instance = nylas_python_sdk.WorkspacesApi(api_client)
    workspace_id = '123e4567-e89b-12d3-a456-426614174000' # str | ID of the workspace to access.

    try:
        # Return a workspace
        api_response = await api_instance.get_workspace(workspace_id)
        print("The response of WorkspacesApi->get_workspace:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling WorkspacesApi->get_workspace: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **workspace_id** | **str**| ID of the workspace to access. | 

### Return type

[**CreateWorkspace200Response**](CreateWorkspace200Response.md)

### Authorization

[NYLAS_API_KEY](../README.md#NYLAS_API_KEY)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | Success. Returns Workspace object. |  -  |
**400** | Error: Bad request. The &#x60;workspace_id&#x60; value isn&#39;t a workspace ID or a valid domain. |  -  |
**401** | Error: Not authenticated |  -  |
**403** | Error: Forbidden. The API key doesn&#39;t have the permission that the request requires. |  -  |
**404** | Error: Not found |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **manually_assign_workspace**
> ManuallyAssignWorkspace200Response manually_assign_workspace(workspace_id, manually_assign_workspace_request)

**Synchronous variant:** `manually_assign_workspace_sync(...)` — same parameters and return type, but blocks until completion instead of requiring `await`.

Update workspace assignments

Manually assigns or removes specified grants to or from a specific workspace. You must specify at
least one grant ID in either `assign_grants` or `remove_grants`. You can include up to 500 grants
per list.

Manual assignment doesn't check email domains. You can assign any grant in the application to any
workspace, including a workspace without a `domain`. Assigning a
grant that's already in another workspace moves it.

Nylas skips grant IDs that don't exist in the application. The request still returns `200`, and
the skipped IDs aren't in `grants_assigned` or `grants_removed`.

### Example

* Bearer (NYLAS_API_KEY) Authentication (NYLAS_API_KEY):

```python
import nylas_python_sdk
from nylas_python_sdk.models.manually_assign_workspace200_response import ManuallyAssignWorkspace200Response
from nylas_python_sdk.models.manually_assign_workspace_request import ManuallyAssignWorkspaceRequest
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
    api_instance = nylas_python_sdk.WorkspacesApi(api_client)
    workspace_id = '123e4567-e89b-12d3-a456-426614174000' # str | ID of the workspace to access.
    manually_assign_workspace_request = nylas_python_sdk.ManuallyAssignWorkspaceRequest() # ManuallyAssignWorkspaceRequest | 

    try:
        # Update workspace assignments
        api_response = await api_instance.manually_assign_workspace(workspace_id, manually_assign_workspace_request)
        print("The response of WorkspacesApi->manually_assign_workspace:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling WorkspacesApi->manually_assign_workspace: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **workspace_id** | **str**| ID of the workspace to access. | 
 **manually_assign_workspace_request** | [**ManuallyAssignWorkspaceRequest**](ManuallyAssignWorkspaceRequest.md)|  | 

### Return type

[**ManuallyAssignWorkspace200Response**](ManuallyAssignWorkspace200Response.md)

### Authorization

[NYLAS_API_KEY](../README.md#NYLAS_API_KEY)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | Success. Returns updated grant information. |  -  |
**400** | Error: Bad request. Common causes:  - The request body is malformed. - Both &#x60;assign_grants&#x60; and &#x60;remove_grants&#x60; are empty or missing. - A list includes more than 500 grant IDs. - A list includes the same grant ID more than once, or a grant ID is in both lists. - The workspace doesn&#39;t exist in the application. |  -  |
**401** | Error: Not authenticated |  -  |
**403** | Error: Forbidden. The API key doesn&#39;t have the permission that the request requires. |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **update_workspace**
> CreateWorkspace200Response update_workspace(workspace_id, update_workspace_request)

**Synchronous variant:** `update_workspace_sync(...)` — same parameters and return type, but blocks until completion instead of requiring `await`.

Update a workspace

Updates the specified workspace. You can't add, change, or remove a workspace's `domain` after
you create the workspace. You can set `auto_group` to `true` only on a workspace that has a `domain`.

On the application's default workspace, you can update only the `policy_id` and `rule_ids` values.

### Example

* Bearer (NYLAS_API_KEY) Authentication (NYLAS_API_KEY):

```python
import nylas_python_sdk
from nylas_python_sdk.models.create_workspace200_response import CreateWorkspace200Response
from nylas_python_sdk.models.update_workspace_request import UpdateWorkspaceRequest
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
    api_instance = nylas_python_sdk.WorkspacesApi(api_client)
    workspace_id = '123e4567-e89b-12d3-a456-426614174000' # str | ID of the workspace to access.
    update_workspace_request = nylas_python_sdk.UpdateWorkspaceRequest() # UpdateWorkspaceRequest | 

    try:
        # Update a workspace
        api_response = await api_instance.update_workspace(workspace_id, update_workspace_request)
        print("The response of WorkspacesApi->update_workspace:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling WorkspacesApi->update_workspace: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **workspace_id** | **str**| ID of the workspace to access. | 
 **update_workspace_request** | [**UpdateWorkspaceRequest**](UpdateWorkspaceRequest.md)|  | 

### Return type

[**CreateWorkspace200Response**](CreateWorkspace200Response.md)

### Authorization

[NYLAS_API_KEY](../README.md#NYLAS_API_KEY)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | Success. Returns updated Workspace object. |  -  |
**400** | Error: Bad request. Common causes:  - The request tried to change the workspace&#39;s &#x60;domain&#x60;. - The request set &#x60;auto_group&#x60; to &#x60;true&#x60; on a workspace without a &#x60;domain&#x60;. - The request changed a value other than &#x60;policy_id&#x60; or &#x60;rule_ids&#x60; on the default workspace. - The request set a &#x60;policy_id&#x60; or &#x60;rule_ids&#x60; value that doesn&#39;t belong to the application. |  -  |
**401** | Error: Not authenticated |  -  |
**403** | Error: Forbidden. The API key doesn&#39;t have the permission that the request requires. |  -  |
**404** | Error: Not found |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

