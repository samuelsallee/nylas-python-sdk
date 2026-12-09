# nylas_python_sdk.AmazonSNSNotificationsApi

All URIs are relative to *https://api.us.nylas.com*

Method | HTTP request | Description
------------- | ------------- | -------------
[**create_sns_channel**](AmazonSNSNotificationsApi.md#create_sns_channel) | **POST** /v3/channels/sns | Create an Amazon SNS channel
[**delete_sns_by_id**](AmazonSNSNotificationsApi.md#delete_sns_by_id) | **DELETE** /v3/channels/sns/{id} | Delete a specific Amazon SNS channel
[**get_sns_by_id**](AmazonSNSNotificationsApi.md#get_sns_by_id) | **GET** /v3/channels/sns/{id} | Get a specific Amazon SNS channel
[**get_sns_channels**](AmazonSNSNotificationsApi.md#get_sns_channels) | **GET** /v3/channels/sns | Get Amazon SNS channels for an application
[**put_sns_by_id**](AmazonSNSNotificationsApi.md#put_sns_by_id) | **PUT** /v3/channels/sns/{id} | Update an Amazon SNS channel


# **create_sns_channel**
> InlineObject27 create_sns_channel(amazon_sns_input_payload)

**Synchronous variant:** `create_sns_channel_sync(...)` — same parameters and return type, but blocks until completion instead of requiring `await`.

Create an Amazon SNS channel

Create an Amazon SNS notification channel in the specified application.

The `topic` must be a valid Amazon SNS topic ARN (starting with `arn:aws:sns:`) for a standard
topic. Nylas rejects FIFO topics (ARNs that end in `.fifo`).


### Example

* Bearer (NYLAS_API_KEY) Authentication (NYLAS_API_KEY):

```python
import nylas_python_sdk
from nylas_python_sdk.models.amazon_sns_input_payload import AmazonSnsInputPayload
from nylas_python_sdk.models.inline_object27 import InlineObject27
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
    api_instance = nylas_python_sdk.AmazonSNSNotificationsApi(api_client)
    amazon_sns_input_payload = nylas_python_sdk.AmazonSnsInputPayload() # AmazonSnsInputPayload | Amazon SNS channel definition

    try:
        # Create an Amazon SNS channel
        api_response = await api_instance.create_sns_channel(amazon_sns_input_payload)
        print("The response of AmazonSNSNotificationsApi->create_sns_channel:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling AmazonSNSNotificationsApi->create_sns_channel: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **amazon_sns_input_payload** | [**AmazonSnsInputPayload**](AmazonSnsInputPayload.md)| Amazon SNS channel definition | 

### Return type

[**InlineObject27**](InlineObject27.md)

### Authorization

[NYLAS_API_KEY](../README.md#NYLAS_API_KEY)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | Amazon SNS channel created |  -  |
**400** | Unable to create Amazon SNS channel |  -  |
**401** | Unauthorized |  -  |
**403** | Forbidden |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **delete_sns_by_id**
> InlineObject15 delete_sns_by_id(id)

**Synchronous variant:** `delete_sns_by_id_sync(...)` — same parameters and return type, but blocks until completion instead of requiring `await`.

Delete a specific Amazon SNS channel

Delete a specific Amazon SNS notification channel from a specific Nylas application.

### Example

* Bearer (NYLAS_API_KEY) Authentication (NYLAS_API_KEY):

```python
import nylas_python_sdk
from nylas_python_sdk.models.inline_object15 import InlineObject15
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
    api_instance = nylas_python_sdk.AmazonSNSNotificationsApi(api_client)
    id = 'id_example' # str | The ID of the Amazon SNS channel to delete.

    try:
        # Delete a specific Amazon SNS channel
        api_response = await api_instance.delete_sns_by_id(id)
        print("The response of AmazonSNSNotificationsApi->delete_sns_by_id:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling AmazonSNSNotificationsApi->delete_sns_by_id: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **id** | **str**| The ID of the Amazon SNS channel to delete. | 

### Return type

[**InlineObject15**](InlineObject15.md)

### Authorization

[NYLAS_API_KEY](../README.md#NYLAS_API_KEY)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | Destination Deleted |  -  |
**401** | Unauthorized |  -  |
**403** | Forbidden |  -  |
**404** | Not Found. No destination in the application matches the ID. |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **get_sns_by_id**
> InlineObject28 get_sns_by_id(id)

**Synchronous variant:** `get_sns_by_id_sync(...)` — same parameters and return type, but blocks until completion instead of requiring `await`.

Get a specific Amazon SNS channel

Get a specific Amazon SNS notification channel from a specific Nylas application.

### Example

* Bearer (NYLAS_API_KEY) Authentication (NYLAS_API_KEY):

```python
import nylas_python_sdk
from nylas_python_sdk.models.inline_object28 import InlineObject28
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
    api_instance = nylas_python_sdk.AmazonSNSNotificationsApi(api_client)
    id = 'id_example' # str | The ID of the Amazon SNS channel to retrieve.

    try:
        # Get a specific Amazon SNS channel
        api_response = await api_instance.get_sns_by_id(id)
        print("The response of AmazonSNSNotificationsApi->get_sns_by_id:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling AmazonSNSNotificationsApi->get_sns_by_id: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **id** | **str**| The ID of the Amazon SNS channel to retrieve. | 

### Return type

[**InlineObject28**](InlineObject28.md)

### Authorization

[NYLAS_API_KEY](../README.md#NYLAS_API_KEY)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | Get specific Amazon SNS channel information |  -  |
**400** | Bad Request. Nylas returns this response when no destination in the application matches the ID. |  -  |
**401** | Unauthorized |  -  |
**403** | Forbidden |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **get_sns_channels**
> InlineObject26 get_sns_channels()

**Synchronous variant:** `get_sns_channels_sync(...)` — same parameters and return type, but blocks until completion instead of requiring `await`.

Get Amazon SNS channels for an application

Get the Amazon SNS notification channels for an application.


### Example

* Bearer (NYLAS_API_KEY) Authentication (NYLAS_API_KEY):

```python
import nylas_python_sdk
from nylas_python_sdk.models.inline_object26 import InlineObject26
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
    api_instance = nylas_python_sdk.AmazonSNSNotificationsApi(api_client)

    try:
        # Get Amazon SNS channels for an application
        api_response = await api_instance.get_sns_channels()
        print("The response of AmazonSNSNotificationsApi->get_sns_channels:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling AmazonSNSNotificationsApi->get_sns_channels: %s\n" % e)
```



### Parameters

This endpoint does not need any parameter.

### Return type

[**InlineObject26**](InlineObject26.md)

### Authorization

[NYLAS_API_KEY](../README.md#NYLAS_API_KEY)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | Get Amazon SNS channel information |  -  |
**400** | Unable to get Amazon SNS channel information |  -  |
**401** | Unauthorized |  -  |
**403** | Forbidden |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **put_sns_by_id**
> InlineObject29 put_sns_by_id(id, put_sns_by_id_request)

**Synchronous variant:** `put_sns_by_id_sync(...)` — same parameters and return type, but blocks until completion instead of requiring `await`.

Update an Amazon SNS channel

Updates the specified Amazon SNS notification channel.

When you make a `PUT` request, Nylas replaces all data in the nested object with the information
included in your request. For more information, see
[Updating objects](/docs/reference/api/#updating-objects).

### Example

* Bearer (NYLAS_API_KEY) Authentication (NYLAS_API_KEY):

```python
import nylas_python_sdk
from nylas_python_sdk.models.inline_object29 import InlineObject29
from nylas_python_sdk.models.put_sns_by_id_request import PutSnsByIdRequest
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
    api_instance = nylas_python_sdk.AmazonSNSNotificationsApi(api_client)
    id = 'id_example' # str | The ID of the Amazon SNS channel to update.
    put_sns_by_id_request = nylas_python_sdk.PutSnsByIdRequest() # PutSnsByIdRequest | The Amazon SNS channel properties to update.

    try:
        # Update an Amazon SNS channel
        api_response = await api_instance.put_sns_by_id(id, put_sns_by_id_request)
        print("The response of AmazonSNSNotificationsApi->put_sns_by_id:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling AmazonSNSNotificationsApi->put_sns_by_id: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **id** | **str**| The ID of the Amazon SNS channel to update. | 
 **put_sns_by_id_request** | [**PutSnsByIdRequest**](PutSnsByIdRequest.md)| The Amazon SNS channel properties to update. | 

### Return type

[**InlineObject29**](InlineObject29.md)

### Authorization

[NYLAS_API_KEY](../README.md#NYLAS_API_KEY)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | Amazon SNS channel updated |  -  |
**400** | Amazon SNS channel not updated |  -  |
**401** | Unauthorized |  -  |
**403** | Forbidden |  -  |
**404** | Not Found. No destination in the application matches the ID. |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

