# nylas_python_sdk.GrantLevelTemplatesApi

All URIs are relative to *https://api.us.nylas.com*

Method | HTTP request | Description
------------- | ------------- | -------------
[**create_grant_level_template**](GrantLevelTemplatesApi.md#create_grant_level_template) | **POST** /v3/grants/{grant_id}/templates | Create a template
[**delete_grant_level_template**](GrantLevelTemplatesApi.md#delete_grant_level_template) | **DELETE** /v3/grants/{grant_id}/templates/{template_id} | Delete a template
[**get_grant_level_template**](GrantLevelTemplatesApi.md#get_grant_level_template) | **GET** /v3/grants/{grant_id}/templates/{template_id} | Return a template
[**get_grant_level_templates**](GrantLevelTemplatesApi.md#get_grant_level_templates) | **GET** /v3/grants/{grant_id}/templates | Return all templates
[**render_grant_level_template**](GrantLevelTemplatesApi.md#render_grant_level_template) | **POST** /v3/grants/{grant_id}/templates/{template_id}/render | Render a template
[**render_grant_level_template_html**](GrantLevelTemplatesApi.md#render_grant_level_template_html) | **POST** /v3/grants/{grant_id}/templates/render | Render template as HTML
[**update_grant_level_template**](GrantLevelTemplatesApi.md#update_grant_level_template) | **PUT** /v3/grants/{grant_id}/templates/{template_id} | Update a template


# **create_grant_level_template**
> InlineObject78 create_grant_level_template(grant_id, create_app_level_template_request=create_app_level_template_request)

**Synchronous variant:** `create_grant_level_template_sync(...)` — same parameters and return type, but blocks until completion instead of requiring `await`.

Create a template

Creates a grant-level template.

### Example

* Bearer (NYLAS_ACCESS_TOKEN) Authentication (ACCESS_TOKEN):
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
    api_instance = nylas_python_sdk.GrantLevelTemplatesApi(api_client)
    grant_id = '6c45fe5e-0bb6-41b9-9acc-ccb15bfc51eb' # str | ID of the grant to access. Use `/me/` to refer to the grant associated with an access token.
    create_app_level_template_request = nylas_python_sdk.CreateAppLevelTemplateRequest() # CreateAppLevelTemplateRequest | Create template request (optional)

    try:
        # Create a template
        api_response = await api_instance.create_grant_level_template(grant_id, create_app_level_template_request=create_app_level_template_request)
        print("The response of GrantLevelTemplatesApi->create_grant_level_template:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling GrantLevelTemplatesApi->create_grant_level_template: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **grant_id** | **str**| ID of the grant to access. Use &#x60;/me/&#x60; to refer to the grant associated with an access token. | 
 **create_app_level_template_request** | [**CreateAppLevelTemplateRequest**](CreateAppLevelTemplateRequest.md)| Create template request | [optional] 

### Return type

[**InlineObject78**](InlineObject78.md)

### Authorization

[ACCESS_TOKEN](../README.md#ACCESS_TOKEN), [NYLAS_API_KEY](../README.md#NYLAS_API_KEY)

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

# **delete_grant_level_template**
> InlineObject39 delete_grant_level_template(grant_id, template_id)

**Synchronous variant:** `delete_grant_level_template_sync(...)` — same parameters and return type, but blocks until completion instead of requiring `await`.

Delete a template

Deletes the specified grant-level template.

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
    api_instance = nylas_python_sdk.GrantLevelTemplatesApi(api_client)
    grant_id = '6c45fe5e-0bb6-41b9-9acc-ccb15bfc51eb' # str | ID of the grant to access. Use `/me/` to refer to the grant associated with an access token.
    template_id = '14c00cc8-648c-4381-ad10-52641d9bac8e' # str | The ID of the template to access.

    try:
        # Delete a template
        api_response = await api_instance.delete_grant_level_template(grant_id, template_id)
        print("The response of GrantLevelTemplatesApi->delete_grant_level_template:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling GrantLevelTemplatesApi->delete_grant_level_template: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **grant_id** | **str**| ID of the grant to access. Use &#x60;/me/&#x60; to refer to the grant associated with an access token. | 
 **template_id** | **str**| The ID of the template to access. | 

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
**400** | Error: Bad request |  -  |
**401** | Unauthorized |  -  |
**403** | Forbidden |  -  |
**404** | Error: Not found |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **get_grant_level_template**
> InlineObject78 get_grant_level_template(grant_id, template_id)

**Synchronous variant:** `get_grant_level_template_sync(...)` — same parameters and return type, but blocks until completion instead of requiring `await`.

Return a template

Returns the specified grant-level template.

### Example

* Bearer (NYLAS_ACCESS_TOKEN) Authentication (ACCESS_TOKEN):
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
    api_instance = nylas_python_sdk.GrantLevelTemplatesApi(api_client)
    grant_id = '6c45fe5e-0bb6-41b9-9acc-ccb15bfc51eb' # str | ID of the grant to access. Use `/me/` to refer to the grant associated with an access token.
    template_id = '14c00cc8-648c-4381-ad10-52641d9bac8e' # str | The ID of the template to access.

    try:
        # Return a template
        api_response = await api_instance.get_grant_level_template(grant_id, template_id)
        print("The response of GrantLevelTemplatesApi->get_grant_level_template:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling GrantLevelTemplatesApi->get_grant_level_template: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **grant_id** | **str**| ID of the grant to access. Use &#x60;/me/&#x60; to refer to the grant associated with an access token. | 
 **template_id** | **str**| The ID of the template to access. | 

### Return type

[**InlineObject78**](InlineObject78.md)

### Authorization

[ACCESS_TOKEN](../README.md#ACCESS_TOKEN), [NYLAS_API_KEY](../README.md#NYLAS_API_KEY)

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

# **get_grant_level_templates**
> InlineObject76 get_grant_level_templates(grant_id, limit=limit, page_token=page_token)

**Synchronous variant:** `get_grant_level_templates_sync(...)` — same parameters and return type, but blocks until completion instead of requiring `await`.

Return all templates

Returns a list of grant-level templates.

### Example

* Bearer (NYLAS_ACCESS_TOKEN) Authentication (ACCESS_TOKEN):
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
    api_instance = nylas_python_sdk.GrantLevelTemplatesApi(api_client)
    grant_id = '6c45fe5e-0bb6-41b9-9acc-ccb15bfc51eb' # str | ID of the grant to access. Use `/me/` to refer to the grant associated with an access token.
    limit = 50 # int | The maximum number of objects to return. See [Pagination](/docs/reference/api/#pagination) for more information. (optional) (default to 50)
    page_token = 'page_token_example' # str | An identifier that specifies which page of data to return. You can get this value from the `next_cursor` response field. See [Pagination](/docs/reference/api/#pagination) for more information. (optional)

    try:
        # Return all templates
        api_response = await api_instance.get_grant_level_templates(grant_id, limit=limit, page_token=page_token)
        print("The response of GrantLevelTemplatesApi->get_grant_level_templates:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling GrantLevelTemplatesApi->get_grant_level_templates: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **grant_id** | **str**| ID of the grant to access. Use &#x60;/me/&#x60; to refer to the grant associated with an access token. | 
 **limit** | **int**| The maximum number of objects to return. See [Pagination](/docs/reference/api/#pagination) for more information. | [optional] [default to 50]
 **page_token** | **str**| An identifier that specifies which page of data to return. You can get this value from the &#x60;next_cursor&#x60; response field. See [Pagination](/docs/reference/api/#pagination) for more information. | [optional] 

### Return type

[**InlineObject76**](InlineObject76.md)

### Authorization

[ACCESS_TOKEN](../README.md#ACCESS_TOKEN), [NYLAS_API_KEY](../README.md#NYLAS_API_KEY)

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
**404** | Error: Not found |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **render_grant_level_template**
> InlineObject81 render_grant_level_template(grant_id, template_id, render_app_level_template_request=render_app_level_template_request)

**Synchronous variant:** `render_grant_level_template_sync(...)` — same parameters and return type, but blocks until completion instead of requiring `await`.

Render a template

Renders the specified template with the provided variables. Nylas looks for a grant-level template
with this ID first. If the grant doesn't have one, it renders the application-level template with
the same ID.

### Example

* Bearer (NYLAS_ACCESS_TOKEN) Authentication (ACCESS_TOKEN):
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
    api_instance = nylas_python_sdk.GrantLevelTemplatesApi(api_client)
    grant_id = '6c45fe5e-0bb6-41b9-9acc-ccb15bfc51eb' # str | ID of the grant to access. Use `/me/` to refer to the grant associated with an access token.
    template_id = '14c00cc8-648c-4381-ad10-52641d9bac8e' # str | The ID of the template to access.
    render_app_level_template_request = nylas_python_sdk.RenderAppLevelTemplateRequest() # RenderAppLevelTemplateRequest |  (optional)

    try:
        # Render a template
        api_response = await api_instance.render_grant_level_template(grant_id, template_id, render_app_level_template_request=render_app_level_template_request)
        print("The response of GrantLevelTemplatesApi->render_grant_level_template:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling GrantLevelTemplatesApi->render_grant_level_template: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **grant_id** | **str**| ID of the grant to access. Use &#x60;/me/&#x60; to refer to the grant associated with an access token. | 
 **template_id** | **str**| The ID of the template to access. | 
 **render_app_level_template_request** | [**RenderAppLevelTemplateRequest**](RenderAppLevelTemplateRequest.md)|  | [optional] 

### Return type

[**InlineObject81**](InlineObject81.md)

### Authorization

[ACCESS_TOKEN](../README.md#ACCESS_TOKEN), [NYLAS_API_KEY](../README.md#NYLAS_API_KEY)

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

# **render_grant_level_template_html**
> InlineObject80 render_grant_level_template_html(grant_id, render_template_html_request=render_template_html_request)

**Synchronous variant:** `render_grant_level_template_html_sync(...)` — same parameters and return type, but blocks until completion instead of requiring `await`.

Render template as HTML

Renders the HTML content of a grant-level template using the provided variables and specified
templating engine.

### Example

* Bearer (NYLAS_ACCESS_TOKEN) Authentication (ACCESS_TOKEN):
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
    api_instance = nylas_python_sdk.GrantLevelTemplatesApi(api_client)
    grant_id = '6c45fe5e-0bb6-41b9-9acc-ccb15bfc51eb' # str | ID of the grant to access. Use `/me/` to refer to the grant associated with an access token.
    render_template_html_request = nylas_python_sdk.RenderTemplateHtmlRequest() # RenderTemplateHtmlRequest |  (optional)

    try:
        # Render template as HTML
        api_response = await api_instance.render_grant_level_template_html(grant_id, render_template_html_request=render_template_html_request)
        print("The response of GrantLevelTemplatesApi->render_grant_level_template_html:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling GrantLevelTemplatesApi->render_grant_level_template_html: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **grant_id** | **str**| ID of the grant to access. Use &#x60;/me/&#x60; to refer to the grant associated with an access token. | 
 **render_template_html_request** | [**RenderTemplateHtmlRequest**](RenderTemplateHtmlRequest.md)|  | [optional] 

### Return type

[**InlineObject80**](InlineObject80.md)

### Authorization

[ACCESS_TOKEN](../README.md#ACCESS_TOKEN), [NYLAS_API_KEY](../README.md#NYLAS_API_KEY)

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
**404** | Error: Not found |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **update_grant_level_template**
> InlineObject78 update_grant_level_template(grant_id, template_id, update_app_level_template_request=update_app_level_template_request)

**Synchronous variant:** `update_grant_level_template_sync(...)` — same parameters and return type, but blocks until completion instead of requiring `await`.

Update a template

Updates the specified grant-level template.

### Example

* Bearer (NYLAS_ACCESS_TOKEN) Authentication (ACCESS_TOKEN):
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
    api_instance = nylas_python_sdk.GrantLevelTemplatesApi(api_client)
    grant_id = '6c45fe5e-0bb6-41b9-9acc-ccb15bfc51eb' # str | ID of the grant to access. Use `/me/` to refer to the grant associated with an access token.
    template_id = '14c00cc8-648c-4381-ad10-52641d9bac8e' # str | The ID of the template to access.
    update_app_level_template_request = nylas_python_sdk.UpdateAppLevelTemplateRequest() # UpdateAppLevelTemplateRequest | Update template request (optional)

    try:
        # Update a template
        api_response = await api_instance.update_grant_level_template(grant_id, template_id, update_app_level_template_request=update_app_level_template_request)
        print("The response of GrantLevelTemplatesApi->update_grant_level_template:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling GrantLevelTemplatesApi->update_grant_level_template: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **grant_id** | **str**| ID of the grant to access. Use &#x60;/me/&#x60; to refer to the grant associated with an access token. | 
 **template_id** | **str**| The ID of the template to access. | 
 **update_app_level_template_request** | [**UpdateAppLevelTemplateRequest**](UpdateAppLevelTemplateRequest.md)| Update template request | [optional] 

### Return type

[**InlineObject78**](InlineObject78.md)

### Authorization

[ACCESS_TOKEN](../README.md#ACCESS_TOKEN), [NYLAS_API_KEY](../README.md#NYLAS_API_KEY)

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

