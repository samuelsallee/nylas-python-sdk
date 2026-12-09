# nylas_python_sdk.NotetakerConfigurationsApi

All URIs are relative to *https://api.us.nylas.com*

Method | HTTP request | Description
------------- | ------------- | -------------
[**create_notetaker_config**](NotetakerConfigurationsApi.md#create_notetaker_config) | **POST** /v3/notetakers/configs | Create a Notetaker Configuration
[**delete_notetaker_config**](NotetakerConfigurationsApi.md#delete_notetaker_config) | **DELETE** /v3/notetakers/configs/{config_id} | Delete a Notetaker Configuration
[**get_all_notetaker_configs**](NotetakerConfigurationsApi.md#get_all_notetaker_configs) | **GET** /v3/notetakers/configs | Return all Notetaker Configurations
[**get_notetaker_config**](NotetakerConfigurationsApi.md#get_notetaker_config) | **GET** /v3/notetakers/configs/{config_id} | Return a Notetaker Configuration
[**update_notetaker_config**](NotetakerConfigurationsApi.md#update_notetaker_config) | **PATCH** /v3/notetakers/configs/{config_id} | Update a Notetaker Configuration


# **create_notetaker_config**
> InlineObject73 create_notetaker_config(create_notetaker_config_request=create_notetaker_config_request)

**Synchronous variant:** `create_notetaker_config_sync(...)` — same parameters and return type, but blocks until completion instead of requiring `await`.

Create a Notetaker Configuration

Creates a new configuration for the application. Configurations define reusable
settings that Notetakers inherit through a hierarchical chain.

The scope of the configuration is determined by which context fields you provide:
- `application_id` only → application scope
- `workspace_id` → workspace scope
- `grant_id` → grant scope. Grant configurations are policy-only: they support
  `dispatch_disabled_until` for [dispatch suppression](/docs/v3/notetaker/dispatch-suppression/)
  and reject `notetaker_settings` and `deduplication_policy`. A request that
  includes `grant_id` and is authenticated with an application API key returns
  `404 Not Found` ("configuration not found").
- Other scopes (calendar, recurring event) are created automatically by the calendar
  and event sync endpoints.

`workspace_id` and `grant_id` are mutually exclusive.

`notetaker_settings` is required for application and workspace configurations. It
can be an empty object.

Each application, workspace, and grant can have one configuration. A request to
create a second one returns `409 Conflict`.

Calendar and event settings are managed through their sync endpoints, not the
public configuration endpoints.

To upload a [custom video output image](/docs/v3/notetaker/custom-video-output/),
send the request as `multipart/form-data` with the JSON body in a part named `config`
and the image in a file part referenced by `notetaker_settings.video_output.file_key`.
Small images (up to 1,376,256 decoded bytes) can be sent inline on `application/json`
requests using `video_output.media_type` and `video_output.data` instead.

### Example

* Bearer (NYLAS_API_KEY) Authentication (NYLAS_API_KEY):

```python
import nylas_python_sdk
from nylas_python_sdk.models.create_notetaker_config_request import CreateNotetakerConfigRequest
from nylas_python_sdk.models.inline_object73 import InlineObject73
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
    api_instance = nylas_python_sdk.NotetakerConfigurationsApi(api_client)
    create_notetaker_config_request = nylas_python_sdk.CreateNotetakerConfigRequest() # CreateNotetakerConfigRequest |  (optional)

    try:
        # Create a Notetaker Configuration
        api_response = await api_instance.create_notetaker_config(create_notetaker_config_request=create_notetaker_config_request)
        print("The response of NotetakerConfigurationsApi->create_notetaker_config:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling NotetakerConfigurationsApi->create_notetaker_config: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **create_notetaker_config_request** | [**CreateNotetakerConfigRequest**](CreateNotetakerConfigRequest.md)|  | [optional] 

### Return type

[**InlineObject73**](InlineObject73.md)

### Authorization

[NYLAS_API_KEY](../README.md#NYLAS_API_KEY)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**201** | Success. Returns the created configuration. |  -  |
**400** | Bad Request |  -  |
**401** | Unauthorized |  -  |
**403** | Forbidden. The API key doesn&#39;t have the permission that this endpoint requires. |  -  |
**404** | Not Found |  -  |
**409** | Conflict. A configuration already exists for the application, workspace, or grant. |  -  |
**429** | Rate limited. The provider or Nylas throttled the request. If a provider throttles a request and says how long to wait, the &#x60;Retry-After&#x60; header gives that number of seconds. When the header is missing, retry with exponential backoff. See [429 rate limit errors by provider](/docs/api/errors/400-response/#429-rate-limit-errors-by-provider). |  * Retry-After - The number of seconds to wait before retrying, rounded up. Present only when the provider, or Nylas for an Agent Account send, said how long to wait. <br>  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **delete_notetaker_config**
> InlineObject75 delete_notetaker_config(config_id)

**Synchronous variant:** `delete_notetaker_config_sync(...)` — same parameters and return type, but blocks until completion instead of requiring `await`.

Delete a Notetaker Configuration

Deletes the specified configuration. If this configuration has children, they
are reparented to this configuration's parent, preserving the hierarchy chain.
You cannot delete the platform default configuration.

### Example

* Bearer (NYLAS_API_KEY) Authentication (NYLAS_API_KEY):

```python
import nylas_python_sdk
from nylas_python_sdk.models.inline_object75 import InlineObject75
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
    api_instance = nylas_python_sdk.NotetakerConfigurationsApi(api_client)
    config_id = 'd4e78fca-2a90-4b6e-91c3-a7f2bcb0d498' # str | The ID of the configuration to access.

    try:
        # Delete a Notetaker Configuration
        api_response = await api_instance.delete_notetaker_config(config_id)
        print("The response of NotetakerConfigurationsApi->delete_notetaker_config:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling NotetakerConfigurationsApi->delete_notetaker_config: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **config_id** | **str**| The ID of the configuration to access. | 

### Return type

[**InlineObject75**](InlineObject75.md)

### Authorization

[NYLAS_API_KEY](../README.md#NYLAS_API_KEY)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | OK |  -  |
**400** | Bad Request |  -  |
**401** | Unauthorized |  -  |
**403** | Forbidden. The API key doesn&#39;t have the permission that this endpoint requires. |  -  |
**404** | Not Found |  -  |
**429** | Rate limited. The provider or Nylas throttled the request. If a provider throttles a request and says how long to wait, the &#x60;Retry-After&#x60; header gives that number of seconds. When the header is missing, retry with exponential backoff. See [429 rate limit errors by provider](/docs/api/errors/400-response/#429-rate-limit-errors-by-provider). |  * Retry-After - The number of seconds to wait before retrying, rounded up. Present only when the provider, or Nylas for an Agent Account send, said how long to wait. <br>  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **get_all_notetaker_configs**
> InlineObject72 get_all_notetaker_configs(limit=limit, offset=offset)

**Synchronous variant:** `get_all_notetaker_configs_sync(...)` — same parameters and return type, but blocks until completion instead of requiring `await`.

Return all Notetaker Configurations

Returns a paginated list of configurations for the application. The list includes
application and workspace configurations, and `custom_key` configurations, which
hold settings that were sent inline when a Notetaker was created. Calendar and
recurring-series configurations are excluded. Requests authenticated with an
application API key don't return grant configurations.

### Example

* Bearer (NYLAS_API_KEY) Authentication (NYLAS_API_KEY):

```python
import nylas_python_sdk
from nylas_python_sdk.models.inline_object72 import InlineObject72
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
    api_instance = nylas_python_sdk.NotetakerConfigurationsApi(api_client)
    limit = 50 # int | The maximum number of configurations to return. (optional) (default to 50)
    offset = 0 # int | The number of items to skip before starting to return results. Use with `limit` to page through results. (optional) (default to 0)

    try:
        # Return all Notetaker Configurations
        api_response = await api_instance.get_all_notetaker_configs(limit=limit, offset=offset)
        print("The response of NotetakerConfigurationsApi->get_all_notetaker_configs:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling NotetakerConfigurationsApi->get_all_notetaker_configs: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **limit** | **int**| The maximum number of configurations to return. | [optional] [default to 50]
 **offset** | **int**| The number of items to skip before starting to return results. Use with &#x60;limit&#x60; to page through results. | [optional] [default to 0]

### Return type

[**InlineObject72**](InlineObject72.md)

### Authorization

[NYLAS_API_KEY](../README.md#NYLAS_API_KEY)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | Success. Returns list of configurations. |  -  |
**400** | Bad Request |  -  |
**401** | Unauthorized |  -  |
**403** | Forbidden. The API key doesn&#39;t have the permission that this endpoint requires. |  -  |
**429** | Rate limited. The provider or Nylas throttled the request. If a provider throttles a request and says how long to wait, the &#x60;Retry-After&#x60; header gives that number of seconds. When the header is missing, retry with exponential backoff. See [429 rate limit errors by provider](/docs/api/errors/400-response/#429-rate-limit-errors-by-provider). |  * Retry-After - The number of seconds to wait before retrying, rounded up. Present only when the provider, or Nylas for an Agent Account send, said how long to wait. <br>  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **get_notetaker_config**
> InlineObject74 get_notetaker_config(config_id, include=include)

**Synchronous variant:** `get_notetaker_config_sync(...)` — same parameters and return type, but blocks until completion instead of requiring `await`.

Return a Notetaker Configuration

Returns the specified configuration with its resolved settings (merged from
all ancestors in the hierarchy). Use `?include=history` to include the version
history of the configuration.

### Example

* Bearer (NYLAS_API_KEY) Authentication (NYLAS_API_KEY):

```python
import nylas_python_sdk
from nylas_python_sdk.models.inline_object74 import InlineObject74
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
    api_instance = nylas_python_sdk.NotetakerConfigurationsApi(api_client)
    config_id = 'd4e78fca-2a90-4b6e-91c3-a7f2bcb0d498' # str | The ID of the configuration to access.
    include = 'history' # str | When set to `history`, the response includes the version history of the configuration. (optional)

    try:
        # Return a Notetaker Configuration
        api_response = await api_instance.get_notetaker_config(config_id, include=include)
        print("The response of NotetakerConfigurationsApi->get_notetaker_config:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling NotetakerConfigurationsApi->get_notetaker_config: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **config_id** | **str**| The ID of the configuration to access. | 
 **include** | **str**| When set to &#x60;history&#x60;, the response includes the version history of the configuration. | [optional] 

### Return type

[**InlineObject74**](InlineObject74.md)

### Authorization

[NYLAS_API_KEY](../README.md#NYLAS_API_KEY)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | Success. Returns the configuration. |  -  |
**401** | Unauthorized |  -  |
**403** | Forbidden. The API key doesn&#39;t have the permission that this endpoint requires. |  -  |
**404** | Not Found |  -  |
**429** | Rate limited. The provider or Nylas throttled the request. If a provider throttles a request and says how long to wait, the &#x60;Retry-After&#x60; header gives that number of seconds. When the header is missing, retry with exponential backoff. See [429 rate limit errors by provider](/docs/api/errors/400-response/#429-rate-limit-errors-by-provider). |  * Retry-After - The number of seconds to wait before retrying, rounded up. Present only when the provider, or Nylas for an Agent Account send, said how long to wait. <br>  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **update_notetaker_config**
> InlineObject74 update_notetaker_config(config_id, update_notetaker_config_request=update_notetaker_config_request)

**Synchronous variant:** `update_notetaker_config_sync(...)` — same parameters and return type, but blocks until completion instead of requiring `await`.

Update a Notetaker Configuration

Updates the specified configuration. Only the fields you include in the request
body are changed; all other fields remain unchanged. Each update increments the
configuration's version number.

To upload a [custom video output image](/docs/v3/notetaker/custom-video-output/),
send the request as `multipart/form-data` with the JSON body in a part named `config`
and the image in a file part referenced by `notetaker_settings.video_output.file_key`.
Small images (up to 1,376,256 decoded bytes) can be sent inline on `application/json`
requests using `video_output.media_type` and `video_output.data` instead.

### Example

* Bearer (NYLAS_API_KEY) Authentication (NYLAS_API_KEY):

```python
import nylas_python_sdk
from nylas_python_sdk.models.inline_object74 import InlineObject74
from nylas_python_sdk.models.update_notetaker_config_request import UpdateNotetakerConfigRequest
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
    api_instance = nylas_python_sdk.NotetakerConfigurationsApi(api_client)
    config_id = 'd4e78fca-2a90-4b6e-91c3-a7f2bcb0d498' # str | The ID of the configuration to access.
    update_notetaker_config_request = nylas_python_sdk.UpdateNotetakerConfigRequest() # UpdateNotetakerConfigRequest |  (optional)

    try:
        # Update a Notetaker Configuration
        api_response = await api_instance.update_notetaker_config(config_id, update_notetaker_config_request=update_notetaker_config_request)
        print("The response of NotetakerConfigurationsApi->update_notetaker_config:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling NotetakerConfigurationsApi->update_notetaker_config: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **config_id** | **str**| The ID of the configuration to access. | 
 **update_notetaker_config_request** | [**UpdateNotetakerConfigRequest**](UpdateNotetakerConfigRequest.md)|  | [optional] 

### Return type

[**InlineObject74**](InlineObject74.md)

### Authorization

[NYLAS_API_KEY](../README.md#NYLAS_API_KEY)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | Success. Returns the configuration. |  -  |
**400** | Bad Request |  -  |
**401** | Unauthorized |  -  |
**403** | Forbidden. The API key doesn&#39;t have the permission that this endpoint requires. |  -  |
**404** | Not Found |  -  |
**429** | Rate limited. The provider or Nylas throttled the request. If a provider throttles a request and says how long to wait, the &#x60;Retry-After&#x60; header gives that number of seconds. When the header is missing, retry with exponential backoff. See [429 rate limit errors by provider](/docs/api/errors/400-response/#429-rate-limit-errors-by-provider). |  * Retry-After - The number of seconds to wait before retrying, rounded up. Present only when the provider, or Nylas for an Agent Account send, said how long to wait. <br>  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

