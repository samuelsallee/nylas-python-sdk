# nylas_python_sdk.ApplicationLevelTemplatesApi

All URIs are relative to *https://api.us.nylas.com*

Method | HTTP request | Description
------------- | ------------- | -------------
[**create_app_level_template**](ApplicationLevelTemplatesApi.md#create_app_level_template) | **POST** /v3/templates | Create a template
[**delete_app_level_template**](ApplicationLevelTemplatesApi.md#delete_app_level_template) | **DELETE** /v3/templates/{template_id} | Delete a template
[**get_app_level_template**](ApplicationLevelTemplatesApi.md#get_app_level_template) | **GET** /v3/templates/{template_id} | Return a template
[**list_app_level_templates**](ApplicationLevelTemplatesApi.md#list_app_level_templates) | **GET** /v3/templates | Return all templates
[**render_app_level_template**](ApplicationLevelTemplatesApi.md#render_app_level_template) | **POST** /v3/templates/{template_id}/render | Render a template
[**render_template_html**](ApplicationLevelTemplatesApi.md#render_template_html) | **POST** /v3/templates/render | Render template as HTML
[**update_app_level_template**](ApplicationLevelTemplatesApi.md#update_app_level_template) | **PUT** /v3/templates/{template_id} | Update a template


# **create_app_level_template**
> InlineObject78 create_app_level_template(create_app_level_template_request=create_app_level_template_request)

**Synchronous variant:** `create_app_level_template_sync(...)` — same parameters and return type, but blocks until completion instead of requiring `await`.

Create a template

Creates an application-level template.

### Example

* Bearer (NYLAS_API_KEY) Authentication (NYLAS_API_KEY):

```python
import nylas_python_sdk
from nylas_python_sdk.models.create_app_level_template_request import CreateAppLevelTemplateRequest
from nylas_python_sdk.models.inline_object78 import InlineObject78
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
    api_instance = nylas_python_sdk.ApplicationLevelTemplatesApi(api_client)
    create_app_level_template_request = nylas_python_sdk.CreateAppLevelTemplateRequest() # CreateAppLevelTemplateRequest | Create template request (optional)

    try:
        # Create a template
        api_response = await api_instance.create_app_level_template(create_app_level_template_request=create_app_level_template_request)
        print("The response of ApplicationLevelTemplatesApi->create_app_level_template:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling ApplicationLevelTemplatesApi->create_app_level_template: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **create_app_level_template_request** | [**CreateAppLevelTemplateRequest**](CreateAppLevelTemplateRequest.md)| Create template request | [optional] 

### Return type

[**InlineObject78**](InlineObject78.md)

### Authorization

[NYLAS_API_KEY](../README.md#NYLAS_API_KEY)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | Success. Returns template. |  -  |
**400** | Error: Bad request |  -  |
**401** | Unauthorized |  -  |
**403** | Forbidden |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **delete_app_level_template**
> InlineObject39 delete_app_level_template(template_id)

**Synchronous variant:** `delete_app_level_template_sync(...)` — same parameters and return type, but blocks until completion instead of requiring `await`.

Delete a template

Deletes the specified application-level template.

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
    api_instance = nylas_python_sdk.ApplicationLevelTemplatesApi(api_client)
    template_id = '14c00cc8-648c-4381-ad10-52641d9bac8e' # str | The ID of the template to access.

    try:
        # Delete a template
        api_response = await api_instance.delete_app_level_template(template_id)
        print("The response of ApplicationLevelTemplatesApi->delete_app_level_template:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling ApplicationLevelTemplatesApi->delete_app_level_template: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **template_id** | **str**| The ID of the template to access. | 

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
**400** | Error: Bad request |  -  |
**401** | Unauthorized |  -  |
**403** | Forbidden |  -  |
**404** | Error: Not found |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **get_app_level_template**
> InlineObject78 get_app_level_template(template_id)

**Synchronous variant:** `get_app_level_template_sync(...)` — same parameters and return type, but blocks until completion instead of requiring `await`.

Return a template

Returns the specified application-level template.

### Example

* Bearer (NYLAS_API_KEY) Authentication (NYLAS_API_KEY):

```python
import nylas_python_sdk
from nylas_python_sdk.models.inline_object78 import InlineObject78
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
    api_instance = nylas_python_sdk.ApplicationLevelTemplatesApi(api_client)
    template_id = '14c00cc8-648c-4381-ad10-52641d9bac8e' # str | The ID of the template to access.

    try:
        # Return a template
        api_response = await api_instance.get_app_level_template(template_id)
        print("The response of ApplicationLevelTemplatesApi->get_app_level_template:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling ApplicationLevelTemplatesApi->get_app_level_template: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **template_id** | **str**| The ID of the template to access. | 

### Return type

[**InlineObject78**](InlineObject78.md)

### Authorization

[NYLAS_API_KEY](../README.md#NYLAS_API_KEY)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | Success. Returns template. |  -  |
**400** | Error: Bad request |  -  |
**401** | Unauthorized |  -  |
**403** | Forbidden |  -  |
**404** | Error: Not found |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **list_app_level_templates**
> InlineObject76 list_app_level_templates(limit=limit, page_token=page_token)

**Synchronous variant:** `list_app_level_templates_sync(...)` — same parameters and return type, but blocks until completion instead of requiring `await`.

Return all templates

Returns a list of application-level templates.

### Example

* Bearer (NYLAS_API_KEY) Authentication (NYLAS_API_KEY):

```python
import nylas_python_sdk
from nylas_python_sdk.models.inline_object76 import InlineObject76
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
    api_instance = nylas_python_sdk.ApplicationLevelTemplatesApi(api_client)
    limit = 50 # int | The maximum number of objects to return. See [Pagination](/docs/reference/api/#pagination) for more information. (optional) (default to 50)
    page_token = 'page_token_example' # str | An identifier that specifies which page of data to return. You can get this value from the `next_cursor` response field. See [Pagination](/docs/reference/api/#pagination) for more information. (optional)

    try:
        # Return all templates
        api_response = await api_instance.list_app_level_templates(limit=limit, page_token=page_token)
        print("The response of ApplicationLevelTemplatesApi->list_app_level_templates:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling ApplicationLevelTemplatesApi->list_app_level_templates: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **limit** | **int**| The maximum number of objects to return. See [Pagination](/docs/reference/api/#pagination) for more information. | [optional] [default to 50]
 **page_token** | **str**| An identifier that specifies which page of data to return. You can get this value from the &#x60;next_cursor&#x60; response field. See [Pagination](/docs/reference/api/#pagination) for more information. | [optional] 

### Return type

[**InlineObject76**](InlineObject76.md)

### Authorization

[NYLAS_API_KEY](../README.md#NYLAS_API_KEY)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | Success. Returns list of templates. |  -  |
**400** | Error: Bad request |  -  |
**401** | Unauthorized |  -  |
**403** | Forbidden |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **render_app_level_template**
> InlineObject81 render_app_level_template(template_id, render_app_level_template_request=render_app_level_template_request)

**Synchronous variant:** `render_app_level_template_sync(...)` — same parameters and return type, but blocks until completion instead of requiring `await`.

Render a template

Renders the specified application-level template with the provided variables.

### Example

* Bearer (NYLAS_API_KEY) Authentication (NYLAS_API_KEY):

```python
import nylas_python_sdk
from nylas_python_sdk.models.inline_object81 import InlineObject81
from nylas_python_sdk.models.render_app_level_template_request import RenderAppLevelTemplateRequest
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
    api_instance = nylas_python_sdk.ApplicationLevelTemplatesApi(api_client)
    template_id = '14c00cc8-648c-4381-ad10-52641d9bac8e' # str | The ID of the template to access.
    render_app_level_template_request = nylas_python_sdk.RenderAppLevelTemplateRequest() # RenderAppLevelTemplateRequest |  (optional)

    try:
        # Render a template
        api_response = await api_instance.render_app_level_template(template_id, render_app_level_template_request=render_app_level_template_request)
        print("The response of ApplicationLevelTemplatesApi->render_app_level_template:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling ApplicationLevelTemplatesApi->render_app_level_template: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **template_id** | **str**| The ID of the template to access. | 
 **render_app_level_template_request** | [**RenderAppLevelTemplateRequest**](RenderAppLevelTemplateRequest.md)|  | [optional] 

### Return type

[**InlineObject81**](InlineObject81.md)

### Authorization

[NYLAS_API_KEY](../README.md#NYLAS_API_KEY)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | Success. Returns rendered template. |  -  |
**400** | Error: Bad request |  -  |
**401** | Unauthorized |  -  |
**403** | Forbidden |  -  |
**404** | Error: Not found |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **render_template_html**
> InlineObject80 render_template_html(render_template_html_request=render_template_html_request)

**Synchronous variant:** `render_template_html_sync(...)` — same parameters and return type, but blocks until completion instead of requiring `await`.

Render template as HTML

Renders the HTML content of an application-level template using the provided variables and specified
templating engine.

### Example

* Bearer (NYLAS_API_KEY) Authentication (NYLAS_API_KEY):

```python
import nylas_python_sdk
from nylas_python_sdk.models.inline_object80 import InlineObject80
from nylas_python_sdk.models.render_template_html_request import RenderTemplateHtmlRequest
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
    api_instance = nylas_python_sdk.ApplicationLevelTemplatesApi(api_client)
    render_template_html_request = nylas_python_sdk.RenderTemplateHtmlRequest() # RenderTemplateHtmlRequest |  (optional)

    try:
        # Render template as HTML
        api_response = await api_instance.render_template_html(render_template_html_request=render_template_html_request)
        print("The response of ApplicationLevelTemplatesApi->render_template_html:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling ApplicationLevelTemplatesApi->render_template_html: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **render_template_html_request** | [**RenderTemplateHtmlRequest**](RenderTemplateHtmlRequest.md)|  | [optional] 

### Return type

[**InlineObject80**](InlineObject80.md)

### Authorization

[NYLAS_API_KEY](../README.md#NYLAS_API_KEY)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | Success. Returns rendered HTML. |  -  |
**400** | Error: Bad request |  -  |
**401** | Unauthorized |  -  |
**403** | Forbidden |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **update_app_level_template**
> InlineObject78 update_app_level_template(template_id, update_app_level_template_request=update_app_level_template_request)

**Synchronous variant:** `update_app_level_template_sync(...)` — same parameters and return type, but blocks until completion instead of requiring `await`.

Update a template

Updates the specified application-level template.

### Example

* Bearer (NYLAS_API_KEY) Authentication (NYLAS_API_KEY):

```python
import nylas_python_sdk
from nylas_python_sdk.models.inline_object78 import InlineObject78
from nylas_python_sdk.models.update_app_level_template_request import UpdateAppLevelTemplateRequest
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
    api_instance = nylas_python_sdk.ApplicationLevelTemplatesApi(api_client)
    template_id = '14c00cc8-648c-4381-ad10-52641d9bac8e' # str | The ID of the template to access.
    update_app_level_template_request = nylas_python_sdk.UpdateAppLevelTemplateRequest() # UpdateAppLevelTemplateRequest | Update template request (optional)

    try:
        # Update a template
        api_response = await api_instance.update_app_level_template(template_id, update_app_level_template_request=update_app_level_template_request)
        print("The response of ApplicationLevelTemplatesApi->update_app_level_template:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling ApplicationLevelTemplatesApi->update_app_level_template: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **template_id** | **str**| The ID of the template to access. | 
 **update_app_level_template_request** | [**UpdateAppLevelTemplateRequest**](UpdateAppLevelTemplateRequest.md)| Update template request | [optional] 

### Return type

[**InlineObject78**](InlineObject78.md)

### Authorization

[NYLAS_API_KEY](../README.md#NYLAS_API_KEY)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | Success. Returns template. |  -  |
**400** | Error: Bad request |  -  |
**401** | Unauthorized |  -  |
**403** | Forbidden |  -  |
**404** | Error: Not found |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

