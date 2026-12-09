# nylas_python_sdk.WebhookNotificationsApi

All URIs are relative to *https://api.us.nylas.com*

Method | HTTP request | Description
------------- | ------------- | -------------
[**delete_webhook_by_id**](WebhookNotificationsApi.md#delete_webhook_by_id) | **DELETE** /v3/webhooks/{id} | Delete a webhook destination
[**get_mock_webhook_payload**](WebhookNotificationsApi.md#get_mock_webhook_payload) | **POST** /v3/webhooks/mock-payload | Get mock notification payload
[**get_webhook_by_id**](WebhookNotificationsApi.md#get_webhook_by_id) | **GET** /v3/webhooks/{id} | Get the destinations for an application by webhook ID
[**get_webhook_destinations_application**](WebhookNotificationsApi.md#get_webhook_destinations_application) | **GET** /v3/webhooks | Get destinations for an application
[**post_new_secret**](WebhookNotificationsApi.md#post_new_secret) | **POST** /v3/webhooks/rotate-secret/{id} | Rotate a webhook secret
[**post_webhook_destinations**](WebhookNotificationsApi.md#post_webhook_destinations) | **POST** /v3/webhooks | Create a webhook destination
[**put_webhook_by_id**](WebhookNotificationsApi.md#put_webhook_by_id) | **PUT** /v3/webhooks/{id} | Update a webhook destination
[**send_test_event**](WebhookNotificationsApi.md#send_test_event) | **POST** /v3/webhooks/send-test-event | Send test event


# **delete_webhook_by_id**
> InlineObject15 delete_webhook_by_id(id)

**Synchronous variant:** `delete_webhook_by_id_sync(...)` — same parameters and return type, but blocks until completion instead of requiring `await`.

Delete a webhook destination

Delete a webhook destination record.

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
    api_instance = nylas_python_sdk.WebhookNotificationsApi(api_client)
    id = 'id_example' # str | 

    try:
        # Delete a webhook destination
        api_response = await api_instance.delete_webhook_by_id(id)
        print("The response of WebhookNotificationsApi->delete_webhook_by_id:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling WebhookNotificationsApi->delete_webhook_by_id: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **id** | **str**|  | 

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
    api_instance = nylas_python_sdk.WebhookNotificationsApi(api_client)
    get_mock_payload_input = nylas_python_sdk.GetMockPayloadInput() # GetMockPayloadInput | Destination definition

    try:
        # Get mock notification payload
        api_response = await api_instance.get_mock_webhook_payload(get_mock_payload_input)
        print("The response of WebhookNotificationsApi->get_mock_webhook_payload:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling WebhookNotificationsApi->get_mock_webhook_payload: %s\n" % e)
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

# **get_webhook_by_id**
> InlineObject13 get_webhook_by_id(id)

**Synchronous variant:** `get_webhook_by_id_sync(...)` — same parameters and return type, but blocks until completion instead of requiring `await`.

Get the destinations for an application by webhook ID

Get the webhook destinations for an application ID by webhook ID

### Example

* Bearer (NYLAS_API_KEY) Authentication (NYLAS_API_KEY):

```python
import nylas_python_sdk
from nylas_python_sdk.models.inline_object13 import InlineObject13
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
    api_instance = nylas_python_sdk.WebhookNotificationsApi(api_client)
    id = 'id_example' # str | 

    try:
        # Get the destinations for an application by webhook ID
        api_response = await api_instance.get_webhook_by_id(id)
        print("The response of WebhookNotificationsApi->get_webhook_by_id:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling WebhookNotificationsApi->get_webhook_by_id: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **id** | **str**|  | 

### Return type

[**InlineObject13**](InlineObject13.md)

### Authorization

[NYLAS_API_KEY](../README.md#NYLAS_API_KEY)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | Destinations Returned |  -  |
**400** | Bad Request. Nylas returns this response when no destination in the application matches the ID. |  -  |
**401** | Unauthorized |  -  |
**403** | Forbidden |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **get_webhook_destinations_application**
> InlineObject7 get_webhook_destinations_application()

**Synchronous variant:** `get_webhook_destinations_application_sync(...)` — same parameters and return type, but blocks until completion instead of requiring `await`.

Get destinations for an application

Get a list of all webhook destinations for an application id.

### Example

* Bearer (NYLAS_API_KEY) Authentication (NYLAS_API_KEY):

```python
import nylas_python_sdk
from nylas_python_sdk.models.inline_object7 import InlineObject7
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
    api_instance = nylas_python_sdk.WebhookNotificationsApi(api_client)

    try:
        # Get destinations for an application
        api_response = await api_instance.get_webhook_destinations_application()
        print("The response of WebhookNotificationsApi->get_webhook_destinations_application:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling WebhookNotificationsApi->get_webhook_destinations_application: %s\n" % e)
```



### Parameters

This endpoint does not need any parameter.

### Return type

[**InlineObject7**](InlineObject7.md)

### Authorization

[NYLAS_API_KEY](../README.md#NYLAS_API_KEY)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | Destinations Returned |  -  |
**400** | Destination not returned |  -  |
**401** | Unauthorized |  -  |
**403** | Forbidden |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **post_new_secret**
> InlineObject16 post_new_secret(id)

**Synchronous variant:** `post_new_secret_sync(...)` — same parameters and return type, but blocks until completion instead of requiring `await`.

Rotate a webhook secret

Update the webhook secret value for a destination. The previous value will immediately stop being used and the new value will take over.

### Webhook notification header

Every webhook notification Nylas sends includes the `x-nylas-signature` header. Depending on the SDK you're using, you might see `X-Nylas-Signature` instead.

### Example

* Bearer (NYLAS_API_KEY) Authentication (NYLAS_API_KEY):

```python
import nylas_python_sdk
from nylas_python_sdk.models.inline_object16 import InlineObject16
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
    api_instance = nylas_python_sdk.WebhookNotificationsApi(api_client)
    id = 'id_example' # str | 

    try:
        # Rotate a webhook secret
        api_response = await api_instance.post_new_secret(id)
        print("The response of WebhookNotificationsApi->post_new_secret:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling WebhookNotificationsApi->post_new_secret: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **id** | **str**|  | 

### Return type

[**InlineObject16**](InlineObject16.md)

### Authorization

[NYLAS_API_KEY](../README.md#NYLAS_API_KEY)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | Webhook Secret Updated |  -  |
**401** | Unauthorized |  -  |
**403** | Forbidden |  -  |
**404** | Not Found. No destination in the application matches the ID. |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **post_webhook_destinations**
> InlineObject11 post_webhook_destinations(destination_input_payload)

**Synchronous variant:** `post_webhook_destinations_sync(...)` — same parameters and return type, but blocks until completion instead of requiring `await`.

Create a webhook destination

Creates a webhook destination with the specified URL and list of trigger types. If you omit
`trigger_types` or pass an empty list, Nylas creates the destination without any trigger types.

### Webhook destinations and retry logic

You should limit the number of webhook destinations you have for each trigger type. When Nylas
retries a webhook, the retry goes to all the destinations for that trigger type. This can result
in _a lot_ of notifications.

Some webhook testing tools rate-limit or block you if your endpoint generates too much traffic.
Nylas blocks Ngrok connections for this reason.

### Webhook notification header

Every webhook notification Nylas sends includes the `x-nylas-signature` header. If you're using
the Nylas SDKs, you might see `X-Nylas-Signature` instead.

### Example

* Bearer (NYLAS_API_KEY) Authentication (NYLAS_API_KEY):

```python
import nylas_python_sdk
from nylas_python_sdk.models.destination_input_payload import DestinationInputPayload
from nylas_python_sdk.models.inline_object11 import InlineObject11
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
    api_instance = nylas_python_sdk.WebhookNotificationsApi(api_client)
    destination_input_payload = nylas_python_sdk.DestinationInputPayload() # DestinationInputPayload | Destination definition

    try:
        # Create a webhook destination
        api_response = await api_instance.post_webhook_destinations(destination_input_payload)
        print("The response of WebhookNotificationsApi->post_webhook_destinations:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling WebhookNotificationsApi->post_webhook_destinations: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **destination_input_payload** | [**DestinationInputPayload**](DestinationInputPayload.md)| Destination definition | 

### Return type

[**InlineObject11**](InlineObject11.md)

### Authorization

[NYLAS_API_KEY](../README.md#NYLAS_API_KEY)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | Webhook Destination Created |  -  |
**400** | Destination not created |  -  |
**401** | Unauthorized |  -  |
**403** | Forbidden |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **put_webhook_by_id**
> InlineObject13 put_webhook_by_id(id, destination_update_payload)

**Synchronous variant:** `put_webhook_by_id_sync(...)` — same parameters and return type, but blocks until completion instead of requiring `await`.

Update a webhook destination

Update the values in a specific webhook destination.

### Limitations

- You only need to specify fields that need to change when you make a request to this endpoint.
Nylas leaves fields that you omit unchanged. If you include `description`, `trigger_types`, or
`notification_email_addresses` with an empty value (`""` or `[]`), Nylas replaces the stored
value with the empty value. Nylas ignores an empty `webhook_url` or `status`.
- You should limit how many webhook destinations you have for each trigger type. When Nylas retries
a webhook, the retry goes to _all destinations for the specific trigger type_. This can result in
a lot of notifications.
- Some webhook testing tools rate-limit or block you if your webhook destination endpoint generates
too much traffic. Nylas blocks Ngrok connections for this reason.

### Example

* Bearer (NYLAS_API_KEY) Authentication (NYLAS_API_KEY):

```python
import nylas_python_sdk
from nylas_python_sdk.models.destination_update_payload import DestinationUpdatePayload
from nylas_python_sdk.models.inline_object13 import InlineObject13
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
    api_instance = nylas_python_sdk.WebhookNotificationsApi(api_client)
    id = 'id_example' # str | 
    destination_update_payload = nylas_python_sdk.DestinationUpdatePayload() # DestinationUpdatePayload | Destination definition

    try:
        # Update a webhook destination
        api_response = await api_instance.put_webhook_by_id(id, destination_update_payload)
        print("The response of WebhookNotificationsApi->put_webhook_by_id:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling WebhookNotificationsApi->put_webhook_by_id: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **id** | **str**|  | 
 **destination_update_payload** | [**DestinationUpdatePayload**](DestinationUpdatePayload.md)| Destination definition | 

### Return type

[**InlineObject13**](InlineObject13.md)

### Authorization

[NYLAS_API_KEY](../README.md#NYLAS_API_KEY)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | Destination Updated |  -  |
**400** | Destination not updated |  -  |
**401** | Unauthorized |  -  |
**403** | Forbidden |  -  |
**404** | Not Found. No destination in the application matches the ID. |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **send_test_event**
> InlineObject18 send_test_event(send_test_event_input)

**Synchronous variant:** `send_test_event_sync(...)` — same parameters and return type, but blocks until completion instead of requiring `await`.

Send test event

Use this endpoint to check if your project's webhook destination is configured correctly. Nylas
sends a test webhook payload to the webhook URL you specify, and listens for a success
acknowledgement.

The secret used is `mock-webhook-secret`.

### Example

* Bearer (NYLAS_API_KEY) Authentication (NYLAS_API_KEY):

```python
import nylas_python_sdk
from nylas_python_sdk.models.inline_object18 import InlineObject18
from nylas_python_sdk.models.send_test_event_input import SendTestEventInput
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
    api_instance = nylas_python_sdk.WebhookNotificationsApi(api_client)
    send_test_event_input = nylas_python_sdk.SendTestEventInput() # SendTestEventInput | Destination definition

    try:
        # Send test event
        api_response = await api_instance.send_test_event(send_test_event_input)
        print("The response of WebhookNotificationsApi->send_test_event:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling WebhookNotificationsApi->send_test_event: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **send_test_event_input** | [**SendTestEventInput**](SendTestEventInput.md)| Destination definition | 

### Return type

[**InlineObject18**](InlineObject18.md)

### Authorization

[NYLAS_API_KEY](../README.md#NYLAS_API_KEY)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | Test event sent |  -  |
**400** | Bad Request |  -  |
**401** | Unauthorized |  -  |
**403** | Forbidden |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

