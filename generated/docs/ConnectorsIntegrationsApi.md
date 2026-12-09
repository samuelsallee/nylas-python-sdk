# nylas_python_sdk.ConnectorsIntegrationsApi

All URIs are relative to *https://api.us.nylas.com*

Method | HTTP request | Description
------------- | ------------- | -------------
[**create_connector**](ConnectorsIntegrationsApi.md#create_connector) | **POST** /v3/connectors | Create a connector
[**delete_connector_by_provider**](ConnectorsIntegrationsApi.md#delete_connector_by_provider) | **DELETE** /v3/connectors/{provider} | Delete a connector
[**detect_provider_by_email**](ConnectorsIntegrationsApi.md#detect_provider_by_email) | **POST** /v3/providers/detect | Detect provider
[**get_connector_all**](ConnectorsIntegrationsApi.md#get_connector_all) | **GET** /v3/connectors | List connectors
[**get_connector_by_provider**](ConnectorsIntegrationsApi.md#get_connector_by_provider) | **GET** /v3/connectors/{provider} | Get connector
[**update_connector_by_provider**](ConnectorsIntegrationsApi.md#update_connector_by_provider) | **PATCH** /v3/connectors/{provider} | Update a connector


# **create_connector**
> CreateConnector201Response create_connector(create_connector_request)

**Synchronous variant:** `create_connector_sync(...)` — same parameters and return type, but blocks until completion instead of requiring `await`.

Create a connector

Create a connector in your Nylas application.

Connectors are how your Nylas application stores information it needs to connect to external
services. Creating a connector is the first step in setting up authentication for your project.
See [Supported providers](/docs/provider-guides/#supported-providers) for more information.

### Example

* Bearer (NYLAS_API_KEY) Authentication (NYLAS_API_KEY):

```python
import nylas_python_sdk
from nylas_python_sdk.models.create_connector201_response import CreateConnector201Response
from nylas_python_sdk.models.create_connector_request import CreateConnectorRequest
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
    api_instance = nylas_python_sdk.ConnectorsIntegrationsApi(api_client)
    create_connector_request = nylas_python_sdk.CreateConnectorRequest() # CreateConnectorRequest | 

    try:
        # Create a connector
        api_response = await api_instance.create_connector(create_connector_request)
        print("The response of ConnectorsIntegrationsApi->create_connector:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling ConnectorsIntegrationsApi->create_connector: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **create_connector_request** | [**CreateConnectorRequest**](CreateConnectorRequest.md)|  | 

### Return type

[**CreateConnector201Response**](CreateConnector201Response.md)

### Authorization

[NYLAS_API_KEY](../README.md#NYLAS_API_KEY)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**201** | Connector Created. The response doesn&#39;t include &#x60;settings&#x60;, &#x60;created_at&#x60;, or &#x60;updated_at&#x60;. |  -  |
**400** | Bad Request |  -  |
**401** | Not Authenticated |  -  |
**403** | Forbidden |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **delete_connector_by_provider**
> DeleteBookingsId200Response delete_connector_by_provider(provider)

**Synchronous variant:** `delete_connector_by_provider_sync(...)` — same parameters and return type, but blocks until completion instead of requiring `await`.

Delete a connector

Deletes the connector for the provider you specify. All grants on the connector stop working right away, and its credentials are deleted too.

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
    api_instance = nylas_python_sdk.ConnectorsIntegrationsApi(api_client)
    provider = 'google' # str | 

    try:
        # Delete a connector
        api_response = await api_instance.delete_connector_by_provider(provider)
        print("The response of ConnectorsIntegrationsApi->delete_connector_by_provider:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling ConnectorsIntegrationsApi->delete_connector_by_provider: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **provider** | **str**|  | 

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
**400** | Bad Request |  -  |
**401** | Not Authenticated |  -  |
**403** | Forbidden |  -  |
**404** | Not Found |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **detect_provider_by_email**
> DetectProviderByEmail200Response detect_provider_by_email(email, all_provider_types=all_provider_types, client_id=client_id)

**Synchronous variant:** `detect_provider_by_email_sync(...)` — same parameters and return type, but blocks until completion instead of requiring `await`.

Detect provider

Returns the provider if one is detected. Requests that pass `client_id` without an API key are rate limited to 20 calls per minute.

### Example

* Bearer (NYLAS_API_KEY) Authentication (NYLAS_API_KEY):

```python
import nylas_python_sdk
from nylas_python_sdk.models.detect_provider_by_email200_response import DetectProviderByEmail200Response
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
    api_instance = nylas_python_sdk.ConnectorsIntegrationsApi(api_client)
    email = 'email_example' # str | Email for detection
    all_provider_types = False # bool | Search by all providers regardless of if they have an existing connector (optional) (default to False)
    client_id = 'client_id_example' # str | The ID of your Nylas application. Include it to make the request without an API key. Requests that use `client_id` are limited to 20 per minute. (optional)

    try:
        # Detect provider
        api_response = await api_instance.detect_provider_by_email(email, all_provider_types=all_provider_types, client_id=client_id)
        print("The response of ConnectorsIntegrationsApi->detect_provider_by_email:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling ConnectorsIntegrationsApi->detect_provider_by_email: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **email** | **str**| Email for detection | 
 **all_provider_types** | **bool**| Search by all providers regardless of if they have an existing connector | [optional] [default to False]
 **client_id** | **str**| The ID of your Nylas application. Include it to make the request without an API key. Requests that use &#x60;client_id&#x60; are limited to 20 per minute. | [optional] 

### Return type

[**DetectProviderByEmail200Response**](DetectProviderByEmail200Response.md)

### Authorization

[NYLAS_API_KEY](../README.md#NYLAS_API_KEY)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | Returns the autodetected provider |  -  |
**400** | Bad Request |  -  |
**401** | Not Authenticated |  -  |
**403** | Forbidden |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **get_connector_all**
> GetConnectorAll200Response get_connector_all(limit=limit, offset=offset)

**Synchronous variant:** `get_connector_all_sync(...)` — same parameters and return type, but blocks until completion instead of requiring `await`.

List connectors

List the connectors in your Nylas application.

### Example

* Bearer (NYLAS_API_KEY) Authentication (NYLAS_API_KEY):

```python
import nylas_python_sdk
from nylas_python_sdk.models.get_connector_all200_response import GetConnectorAll200Response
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
    api_instance = nylas_python_sdk.ConnectorsIntegrationsApi(api_client)
    limit = 10 # int | Limit the number of results in a connector list. (optional) (default to 10)
    offset = 56 # int | Offset the list of results in a connector list. (optional)

    try:
        # List connectors
        api_response = await api_instance.get_connector_all(limit=limit, offset=offset)
        print("The response of ConnectorsIntegrationsApi->get_connector_all:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling ConnectorsIntegrationsApi->get_connector_all: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **limit** | **int**| Limit the number of results in a connector list. | [optional] [default to 10]
 **offset** | **int**| Offset the list of results in a connector list. | [optional] 

### Return type

[**GetConnectorAll200Response**](GetConnectorAll200Response.md)

### Authorization

[NYLAS_API_KEY](../README.md#NYLAS_API_KEY)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | Returns an array of Connector objects. |  -  |
**400** | Bad Request |  -  |
**401** | Not Authenticated |  -  |
**403** | Forbidden |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **get_connector_by_provider**
> GetConnectorByProvider200Response get_connector_by_provider(provider)

**Synchronous variant:** `get_connector_by_provider_sync(...)` — same parameters and return type, but blocks until completion instead of requiring `await`.

Get connector

Returns a connector for the specified provider.

### Example

* Bearer (NYLAS_API_KEY) Authentication (NYLAS_API_KEY):

```python
import nylas_python_sdk
from nylas_python_sdk.models.get_connector_by_provider200_response import GetConnectorByProvider200Response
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
    api_instance = nylas_python_sdk.ConnectorsIntegrationsApi(api_client)
    provider = 'google' # str | 

    try:
        # Get connector
        api_response = await api_instance.get_connector_by_provider(provider)
        print("The response of ConnectorsIntegrationsApi->get_connector_by_provider:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling ConnectorsIntegrationsApi->get_connector_by_provider: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **provider** | **str**|  | 

### Return type

[**GetConnectorByProvider200Response**](GetConnectorByProvider200Response.md)

### Authorization

[NYLAS_API_KEY](../README.md#NYLAS_API_KEY)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | Returns a connector object |  -  |
**400** | Bad Request |  -  |
**401** | Not Authenticated |  -  |
**403** | Forbidden |  -  |
**404** | Not Found |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **update_connector_by_provider**
> GetConnectorByProvider200Response update_connector_by_provider(provider, update_connector_by_provider_request)

**Synchronous variant:** `update_connector_by_provider_sync(...)` — same parameters and return type, but blocks until completion instead of requiring `await`.

Update a connector

Update the connector for the specified provider.

When you make a `PATCH` request, Nylas replaces all data in the nested object with the information
included in your request. For more information, see
[Updating objects](/docs/reference/api/#updating-objects).

### Example

* Bearer (NYLAS_API_KEY) Authentication (NYLAS_API_KEY):

```python
import nylas_python_sdk
from nylas_python_sdk.models.get_connector_by_provider200_response import GetConnectorByProvider200Response
from nylas_python_sdk.models.update_connector_by_provider_request import UpdateConnectorByProviderRequest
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
    api_instance = nylas_python_sdk.ConnectorsIntegrationsApi(api_client)
    provider = 'google' # str | 
    update_connector_by_provider_request = nylas_python_sdk.UpdateConnectorByProviderRequest() # UpdateConnectorByProviderRequest | 

    try:
        # Update a connector
        api_response = await api_instance.update_connector_by_provider(provider, update_connector_by_provider_request)
        print("The response of ConnectorsIntegrationsApi->update_connector_by_provider:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling ConnectorsIntegrationsApi->update_connector_by_provider: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **provider** | **str**|  | 
 **update_connector_by_provider_request** | [**UpdateConnectorByProviderRequest**](UpdateConnectorByProviderRequest.md)|  | 

### Return type

[**GetConnectorByProvider200Response**](GetConnectorByProvider200Response.md)

### Authorization

[NYLAS_API_KEY](../README.md#NYLAS_API_KEY)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | Returns the connector object (previously called an integration) for the provider you specify. The response doesn&#39;t include &#x60;active_credential_id&#x60;. |  -  |
**400** | Bad Request |  -  |
**401** | Not Authenticated |  -  |
**403** | Forbidden |  -  |
**404** | Not Found |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

