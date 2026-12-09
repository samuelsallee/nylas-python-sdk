# nylas_python_sdk.ApplicationsApi

All URIs are relative to *https://api.us.nylas.com*

Method | HTTP request | Description
------------- | ------------- | -------------
[**add_callback_uri**](ApplicationsApi.md#add_callback_uri) | **POST** /v3/applications/redirect-uris | Add callback URI to application
[**delete_callback_uri**](ApplicationsApi.md#delete_callback_uri) | **DELETE** /v3/applications/redirect-uris/{id} | Delete a callback URI
[**get_all_callback_uris**](ApplicationsApi.md#get_all_callback_uris) | **GET** /v3/applications/redirect-uris | Get an application&#39;s callback URIs
[**get_application**](ApplicationsApi.md#get_application) | **GET** /v3/applications | Get application
[**get_application_callback_uri**](ApplicationsApi.md#get_application_callback_uri) | **GET** /v3/applications/redirect-uris/{id} | Return a callback URI
[**update_application**](ApplicationsApi.md#update_application) | **PATCH** /v3/applications | Update an application
[**update_callback_uri**](ApplicationsApi.md#update_callback_uri) | **PATCH** /v3/applications/redirect-uris/{id} | Update a callback URI


# **add_callback_uri**
> AddCallbackUri200Response add_callback_uri(add_callback_uri_request)

**Synchronous variant:** `add_callback_uri_sync(...)` — same parameters and return type, but blocks until completion instead of requiring `await`.

Add callback URI to application

Adds a callback URI to the specified Nylas application. Nylas uses callback URIs to redirect users
to your project after they complete the authentication flow. If you don't specify a `platform`,
Nylas defaults to `web`.

The OAuth protocol requires that you include the `client_secret` field for calls made to this
endpoint, depending on the `platform` you define. If you're using
[OAuth 2.0 with PKCE](/docs/v3/auth/hosted-oauth-accesstoken/#create-grants-with-oauth-2.0-and-pkce)
and your platform is `js`, `ios`, `android`, or `desktop`, the `client_secret` field is not
required.

### Example

* Bearer (NYLAS_API_KEY) Authentication (NYLAS_API_KEY):

```python
import nylas_python_sdk
from nylas_python_sdk.models.add_callback_uri200_response import AddCallbackUri200Response
from nylas_python_sdk.models.add_callback_uri_request import AddCallbackUriRequest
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
    api_instance = nylas_python_sdk.ApplicationsApi(api_client)
    add_callback_uri_request = nylas_python_sdk.AddCallbackUriRequest() # AddCallbackUriRequest | 

    try:
        # Add callback URI to application
        api_response = await api_instance.add_callback_uri(add_callback_uri_request)
        print("The response of ApplicationsApi->add_callback_uri:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling ApplicationsApi->add_callback_uri: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **add_callback_uri_request** | [**AddCallbackUriRequest**](AddCallbackUriRequest.md)|  | 

### Return type

[**AddCallbackUri200Response**](AddCallbackUri200Response.md)

### Authorization

[NYLAS_API_KEY](../README.md#NYLAS_API_KEY)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | Returns callback URI |  -  |
**400** | Bad Request |  -  |
**401** | Not Authenticated |  -  |
**403** | Forbidden |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **delete_callback_uri**
> DeleteBookingsId200Response delete_callback_uri(id)

**Synchronous variant:** `delete_callback_uri_sync(...)` — same parameters and return type, but blocks until completion instead of requiring `await`.

Delete a callback URI

Deletes the specified callback URI.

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
    api_instance = nylas_python_sdk.ApplicationsApi(api_client)
    id = '0556d035-6cb6-4262-a035-6b77e11cf8fc' # str | 

    try:
        # Delete a callback URI
        api_response = await api_instance.delete_callback_uri(id)
        print("The response of ApplicationsApi->delete_callback_uri:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling ApplicationsApi->delete_callback_uri: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **id** | **str**|  | 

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
**401** | Not Authenticated |  -  |
**403** | Forbidden |  -  |
**404** | Not Found |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **get_all_callback_uris**
> GetAllCallbackUris200Response get_all_callback_uris()

**Synchronous variant:** `get_all_callback_uris_sync(...)` — same parameters and return type, but blocks until completion instead of requiring `await`.

Get an application's callback URIs

Returns a list of callback URIs for the specified Nylas application.

### Example

* Bearer (NYLAS_API_KEY) Authentication (NYLAS_API_KEY):

```python
import nylas_python_sdk
from nylas_python_sdk.models.get_all_callback_uris200_response import GetAllCallbackUris200Response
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
    api_instance = nylas_python_sdk.ApplicationsApi(api_client)

    try:
        # Get an application's callback URIs
        api_response = await api_instance.get_all_callback_uris()
        print("The response of ApplicationsApi->get_all_callback_uris:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling ApplicationsApi->get_all_callback_uris: %s\n" % e)
```



### Parameters

This endpoint does not need any parameter.

### Return type

[**GetAllCallbackUris200Response**](GetAllCallbackUris200Response.md)

### Authorization

[NYLAS_API_KEY](../README.md#NYLAS_API_KEY)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | Returns a list of callback URIs |  -  |
**400** | Bad Request |  -  |
**401** | Not Authenticated |  -  |
**403** | Forbidden |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **get_application**
> GetApplication200Response get_application()

**Synchronous variant:** `get_application_sync(...)` — same parameters and return type, but blocks until completion instead of requiring `await`.

Get application

Gets the application object

### Example

* Bearer (NYLAS_API_KEY) Authentication (NYLAS_API_KEY):

```python
import nylas_python_sdk
from nylas_python_sdk.models.get_application200_response import GetApplication200Response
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
    api_instance = nylas_python_sdk.ApplicationsApi(api_client)

    try:
        # Get application
        api_response = await api_instance.get_application()
        print("The response of ApplicationsApi->get_application:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling ApplicationsApi->get_application: %s\n" % e)
```



### Parameters

This endpoint does not need any parameter.

### Return type

[**GetApplication200Response**](GetApplication200Response.md)

### Authorization

[NYLAS_API_KEY](../README.md#NYLAS_API_KEY)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | Returns Application object |  -  |
**400** | Bad Request |  -  |
**401** | Not Authenticated |  -  |
**403** | Forbidden |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **get_application_callback_uri**
> AddCallbackUri200Response get_application_callback_uri(id)

**Synchronous variant:** `get_application_callback_uri_sync(...)` — same parameters and return type, but blocks until completion instead of requiring `await`.

Return a callback URI

Returns the specified callback URI.

### Example

* Bearer (NYLAS_API_KEY) Authentication (NYLAS_API_KEY):

```python
import nylas_python_sdk
from nylas_python_sdk.models.add_callback_uri200_response import AddCallbackUri200Response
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
    api_instance = nylas_python_sdk.ApplicationsApi(api_client)
    id = '0556d035-6cb6-4262-a035-6b77e11cf8fc' # str | 

    try:
        # Return a callback URI
        api_response = await api_instance.get_application_callback_uri(id)
        print("The response of ApplicationsApi->get_application_callback_uri:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling ApplicationsApi->get_application_callback_uri: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **id** | **str**|  | 

### Return type

[**AddCallbackUri200Response**](AddCallbackUri200Response.md)

### Authorization

[NYLAS_API_KEY](../README.md#NYLAS_API_KEY)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | Returns callback URI |  -  |
**401** | Not Authenticated |  -  |
**403** | Forbidden |  -  |
**404** | Not Found |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **update_application**
> GetApplication200Response update_application(application_object)

**Synchronous variant:** `update_application_sync(...)` — same parameters and return type, but blocks until completion instead of requiring `await`.

Update an application

Updates a Nylas application using the client ID associated with the specified API key.

When you make a `PATCH` request, Nylas replaces all data in the nested object with the information
included in your request. For more information, see
[Updating objects](/docs/reference/api/#updating-objects).

Nylas ignores `application_id`, `organization_id`, `region`, `environment`, and `callback_uris`
in the request body. To change an application's callback URIs, use the
[callback URI endpoints](/docs/reference/api/applications/add_callback_uri/).

### Example

* Bearer (NYLAS_API_KEY) Authentication (NYLAS_API_KEY):

```python
import nylas_python_sdk
from nylas_python_sdk.models.application_object import ApplicationObject
from nylas_python_sdk.models.get_application200_response import GetApplication200Response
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
    api_instance = nylas_python_sdk.ApplicationsApi(api_client)
    application_object = nylas_python_sdk.ApplicationObject() # ApplicationObject | 

    try:
        # Update an application
        api_response = await api_instance.update_application(application_object)
        print("The response of ApplicationsApi->update_application:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling ApplicationsApi->update_application: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **application_object** | [**ApplicationObject**](ApplicationObject.md)|  | 

### Return type

[**GetApplication200Response**](GetApplication200Response.md)

### Authorization

[NYLAS_API_KEY](../README.md#NYLAS_API_KEY)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | Returns application object |  -  |
**400** | Bad Request |  -  |
**401** | Not Authenticated |  -  |
**403** | Forbidden |  -  |
**404** | Not Found |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **update_callback_uri**
> AddCallbackUri200Response update_callback_uri(id, add_callback_uri_request)

**Synchronous variant:** `update_callback_uri_sync(...)` — same parameters and return type, but blocks until completion instead of requiring `await`.

Update a callback URI

Updates the specified callback URI.

If you don't include `platform`, Nylas sets it to `web` and keeps the existing `settings`. Include
`platform` (and `settings` for `js`, `ios`, and `android`) on every update.

When you make a `PATCH` request, Nylas replaces all data in the nested object with the information
included in your request. For more information, see
[Updating objects](/docs/reference/api/#updating-objects).

### Example

* Bearer (NYLAS_API_KEY) Authentication (NYLAS_API_KEY):

```python
import nylas_python_sdk
from nylas_python_sdk.models.add_callback_uri200_response import AddCallbackUri200Response
from nylas_python_sdk.models.add_callback_uri_request import AddCallbackUriRequest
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
    api_instance = nylas_python_sdk.ApplicationsApi(api_client)
    id = '0556d035-6cb6-4262-a035-6b77e11cf8fc' # str | 
    add_callback_uri_request = nylas_python_sdk.AddCallbackUriRequest() # AddCallbackUriRequest | 

    try:
        # Update a callback URI
        api_response = await api_instance.update_callback_uri(id, add_callback_uri_request)
        print("The response of ApplicationsApi->update_callback_uri:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling ApplicationsApi->update_callback_uri: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **id** | **str**|  | 
 **add_callback_uri_request** | [**AddCallbackUriRequest**](AddCallbackUriRequest.md)|  | 

### Return type

[**AddCallbackUri200Response**](AddCallbackUri200Response.md)

### Authorization

[NYLAS_API_KEY](../README.md#NYLAS_API_KEY)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | Returns callback URI |  -  |
**400** | Bad Request |  -  |
**401** | Not Authenticated |  -  |
**403** | Forbidden |  -  |
**404** | Not Found |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

