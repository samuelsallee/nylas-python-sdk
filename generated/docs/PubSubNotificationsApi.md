# nylas_python_sdk.PubSubNotificationsApi

All URIs are relative to *https://api.us.nylas.com*

Method | HTTP request | Description
------------- | ------------- | -------------
[**create_pubsub_channel**](PubSubNotificationsApi.md#create_pubsub_channel) | **POST** /v3/channels/pubsub | Create a Pub/Sub channel
[**delete_pubsub_by_id**](PubSubNotificationsApi.md#delete_pubsub_by_id) | **DELETE** /v3/channels/pubsub/{id} | Delete a specific Pub/Sub channel
[**get_mock_webhook_payload**](PubSubNotificationsApi.md#get_mock_webhook_payload) | **POST** /v3/webhooks/mock-payload | Get mock notification payload
[**get_pubsub_by_id**](PubSubNotificationsApi.md#get_pubsub_by_id) | **GET** /v3/channels/pubsub/{id} | Get a specific Pub/Sub channel
[**get_pubsub_channels**](PubSubNotificationsApi.md#get_pubsub_channels) | **GET** /v3/channels/pubsub | Get Pub/Sub channels for an application
[**put_pubsub_by_id**](PubSubNotificationsApi.md#put_pubsub_by_id) | **PUT** /v3/channels/pubsub/{id} | Update a Pub/Sub channel


# **create_pubsub_channel**
> InlineObject21 create_pubsub_channel(pubsub_input_payload)

**Synchronous variant:** `create_pubsub_channel_sync(...)` — same parameters and return type, but blocks until completion instead of requiring `await`.

Create a Pub/Sub channel

Create a Pub/Sub channel in the specified application.


### Example

* Bearer (NYLAS_API_KEY) Authentication (NYLAS_API_KEY):

```python
import nylas_python_sdk
from nylas_python_sdk.models.inline_object21 import InlineObject21
from nylas_python_sdk.models.pubsub_input_payload import PubsubInputPayload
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
    api_instance = nylas_python_sdk.PubSubNotificationsApi(api_client)
    pubsub_input_payload = nylas_python_sdk.PubsubInputPayload() # PubsubInputPayload | Destination definition

    try:
        # Create a Pub/Sub channel
        api_response = await api_instance.create_pubsub_channel(pubsub_input_payload)
        print("The response of PubSubNotificationsApi->create_pubsub_channel:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling PubSubNotificationsApi->create_pubsub_channel: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **pubsub_input_payload** | [**PubsubInputPayload**](PubsubInputPayload.md)| Destination definition | 

### Return type

[**InlineObject21**](InlineObject21.md)

### Authorization

[NYLAS_API_KEY](../README.md#NYLAS_API_KEY)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | Pub/Sub channel created |  -  |
**400** | Unable to create Pub/Sub channel |  -  |
**401** | Unauthorized |  -  |
**403** | Forbidden |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **delete_pubsub_by_id**
> InlineObject15 delete_pubsub_by_id(id)

**Synchronous variant:** `delete_pubsub_by_id_sync(...)` — same parameters and return type, but blocks until completion instead of requiring `await`.

Delete a specific Pub/Sub channel

Delete a specific Pub/Sub channel from a specific Nylas application.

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
    api_instance = nylas_python_sdk.PubSubNotificationsApi(api_client)
    id = 'id_example' # str | The ID of the Pub/Sub channel to delete.

    try:
        # Delete a specific Pub/Sub channel
        api_response = await api_instance.delete_pubsub_by_id(id)
        print("The response of PubSubNotificationsApi->delete_pubsub_by_id:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling PubSubNotificationsApi->delete_pubsub_by_id: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **id** | **str**| The ID of the Pub/Sub channel to delete. | 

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

# **get_mock_webhook_payload**
> InlineObject17 get_mock_webhook_payload(get_mock_payload_input)

**Synchronous variant:** `get_mock_webhook_payload_sync(...)` — same parameters and return type, but blocks until completion instead of requiring `await`.

Get mock notification payload

Use this endpoint to see an example notification payload for the trigger type you specify. Nylas
returns the payload in the response and doesn't send a notification.

### Example

* Bearer (NYLAS_API_KEY) Authentication (NYLAS_API_KEY):

```python
import nylas_python_sdk
from nylas_python_sdk.models.get_mock_payload_input import GetMockPayloadInput
from nylas_python_sdk.models.inline_object17 import InlineObject17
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
    api_instance = nylas_python_sdk.PubSubNotificationsApi(api_client)
    get_mock_payload_input = nylas_python_sdk.GetMockPayloadInput() # GetMockPayloadInput | Destination definition

    try:
        # Get mock notification payload
        api_response = await api_instance.get_mock_webhook_payload(get_mock_payload_input)
        print("The response of PubSubNotificationsApi->get_mock_webhook_payload:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling PubSubNotificationsApi->get_mock_webhook_payload: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **get_mock_payload_input** | [**GetMockPayloadInput**](GetMockPayloadInput.md)| Destination definition | 

### Return type

[**InlineObject17**](InlineObject17.md)

### Authorization

[NYLAS_API_KEY](../README.md#NYLAS_API_KEY)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | Webhook Payload Returned |  -  |
**400** | Bad Request |  -  |
**401** | Unauthorized |  -  |
**403** | Forbidden |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **get_pubsub_by_id**
> InlineObject23 get_pubsub_by_id(id)

**Synchronous variant:** `get_pubsub_by_id_sync(...)` — same parameters and return type, but blocks until completion instead of requiring `await`.

Get a specific Pub/Sub channel

Get a specific Pub/Sub channel from a specific Nylas application.

### Example

* Bearer (NYLAS_API_KEY) Authentication (NYLAS_API_KEY):

```python
import nylas_python_sdk
from nylas_python_sdk.models.inline_object23 import InlineObject23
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
    api_instance = nylas_python_sdk.PubSubNotificationsApi(api_client)
    id = 'id_example' # str | The ID of the Pub/Sub channel to retrieve.

    try:
        # Get a specific Pub/Sub channel
        api_response = await api_instance.get_pubsub_by_id(id)
        print("The response of PubSubNotificationsApi->get_pubsub_by_id:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling PubSubNotificationsApi->get_pubsub_by_id: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **id** | **str**| The ID of the Pub/Sub channel to retrieve. | 

### Return type

[**InlineObject23**](InlineObject23.md)

### Authorization

[NYLAS_API_KEY](../README.md#NYLAS_API_KEY)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | Get specific Pub/Sub channel information |  -  |
**400** | Bad Request. Nylas returns this response when no destination in the application matches the ID. |  -  |
**401** | Unauthorized |  -  |
**403** | Forbidden |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **get_pubsub_channels**
> InlineObject19 get_pubsub_channels()

**Synchronous variant:** `get_pubsub_channels_sync(...)` — same parameters and return type, but blocks until completion instead of requiring `await`.

Get Pub/Sub channels for an application

Get the Pub/Sub channels for an application.


### Example

* Bearer (NYLAS_API_KEY) Authentication (NYLAS_API_KEY):

```python
import nylas_python_sdk
from nylas_python_sdk.models.inline_object19 import InlineObject19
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
    api_instance = nylas_python_sdk.PubSubNotificationsApi(api_client)

    try:
        # Get Pub/Sub channels for an application
        api_response = await api_instance.get_pubsub_channels()
        print("The response of PubSubNotificationsApi->get_pubsub_channels:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling PubSubNotificationsApi->get_pubsub_channels: %s\n" % e)
```



### Parameters

This endpoint does not need any parameter.

### Return type

[**InlineObject19**](InlineObject19.md)

### Authorization

[NYLAS_API_KEY](../README.md#NYLAS_API_KEY)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | Get Pub/Sub channel information |  -  |
**400** | Unable to get Pub/Sub channel information |  -  |
**401** | Unauthorized |  -  |
**403** | Forbidden |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **put_pubsub_by_id**
> InlineObject24 put_pubsub_by_id(id, put_pubsub_by_id_request)

**Synchronous variant:** `put_pubsub_by_id_sync(...)` — same parameters and return type, but blocks until completion instead of requiring `await`.

Update a Pub/Sub channel

Updates the specified Pub/Sub channel.

When you make a `PUT` request, Nylas replaces all data in the nested object with the information
included in your request. For more information, see
[Updating objects](/docs/reference/api/#updating-objects).

### Example

* Bearer (NYLAS_API_KEY) Authentication (NYLAS_API_KEY):

```python
import nylas_python_sdk
from nylas_python_sdk.models.inline_object24 import InlineObject24
from nylas_python_sdk.models.put_pubsub_by_id_request import PutPubsubByIdRequest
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
    api_instance = nylas_python_sdk.PubSubNotificationsApi(api_client)
    id = 'id_example' # str | The ID of the Pub/Sub channel to update.
    put_pubsub_by_id_request = nylas_python_sdk.PutPubsubByIdRequest() # PutPubsubByIdRequest | The Pub/Sub channel properties to update.

    try:
        # Update a Pub/Sub channel
        api_response = await api_instance.put_pubsub_by_id(id, put_pubsub_by_id_request)
        print("The response of PubSubNotificationsApi->put_pubsub_by_id:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling PubSubNotificationsApi->put_pubsub_by_id: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **id** | **str**| The ID of the Pub/Sub channel to update. | 
 **put_pubsub_by_id_request** | [**PutPubsubByIdRequest**](PutPubsubByIdRequest.md)| The Pub/Sub channel properties to update. | 

### Return type

[**InlineObject24**](InlineObject24.md)

### Authorization

[NYLAS_API_KEY](../README.md#NYLAS_API_KEY)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | Pub/Sub channel updated |  -  |
**400** | Pub/Sub channel not updated |  -  |
**401** | Unauthorized |  -  |
**403** | Forbidden |  -  |
**404** | Not Found. No destination in the application matches the ID. |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

