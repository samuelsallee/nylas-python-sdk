# nylas_python_sdk.BookingsApi

All URIs are relative to *https://api.us.nylas.com*

Method | HTTP request | Description
------------- | ------------- | -------------
[**delete_bookings_id**](BookingsApi.md#delete_bookings_id) | **DELETE** /v3/scheduling/bookings/{booking_id} | Delete a booking
[**get_bookings_id**](BookingsApi.md#get_bookings_id) | **GET** /v3/scheduling/bookings/{booking_id} | Return a booking
[**patch_bookings_id**](BookingsApi.md#patch_bookings_id) | **PATCH** /v3/scheduling/bookings/{booking_id} | Reschedule a booking
[**post_bookings**](BookingsApi.md#post_bookings) | **POST** /v3/scheduling/bookings | Book an event
[**put_bookings_id**](BookingsApi.md#put_bookings_id) | **PUT** /v3/scheduling/bookings/{booking_id} | Confirm a booking


# **delete_bookings_id**
> DeleteBookingsId200Response delete_bookings_id(booking_id, configuration_id=configuration_id, slug=slug, client_id=client_id, delete_bookings_id_request=delete_bookings_id_request)

**Synchronous variant:** `delete_bookings_id_sync(...)` — same parameters and return type, but blocks until completion instead of requiring `await`.

Delete a booking

Deletes the specified booking. Nylas also cancels the associated event on the provider.

Nylas validates the provided session ID and uses it to retrieve the related
[Configuration object](/docs/reference/api/configurations/). If you created a public
Configuration, you don't need to include the `Authorization` request header with a session ID, but
you do need to pass the Configuration object ID as a query parameter.

### Example

* Bearer (Session ID) Authentication (SCHEDULER_SESSION_TOKEN):

```python
import nylas_python_sdk
from nylas_python_sdk.models.delete_bookings_id200_response import DeleteBookingsId200Response
from nylas_python_sdk.models.delete_bookings_id_request import DeleteBookingsIdRequest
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

# Configure Bearer authorization (Session ID): SCHEDULER_SESSION_TOKEN
configuration = nylas_python_sdk.Configuration(
    access_token = os.environ["BEARER_TOKEN"]
)

# Enter a context with an instance of the API client
async with nylas_python_sdk.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = nylas_python_sdk.BookingsApi(api_client)
    booking_id = 'booking_id_example' # str | The ID of the booking object to access.
    configuration_id = 'configuration_id_example' # str | The ID of the Configuration object used for calculating availability. Omit `configuration_id` when you use session authentication (`requires_session_auth: true`). The session identifies the Configuration. If you send `configuration_id` for a Configuration that requires session authentication, Nylas returns a `404` error. (optional)
    slug = 'slug_example' # str | The Configuration object slug. You can use this with the `client_id` instead of using the `configuration_id`. Omit `slug` when you use session authentication (`requires_session_auth: true`) or the `configuration_id`. If you send `slug` for a Configuration that requires session authentication, Nylas returns a `404` error. (optional)
    client_id = 'client_id_example' # str | The client ID that was used to create the Configuration object. Required only if you're using `slug`. (optional)
    delete_bookings_id_request = {"cancellation_reason":"I am no longer available at this time."} # DeleteBookingsIdRequest |  (optional)

    try:
        # Delete a booking
        api_response = await api_instance.delete_bookings_id(booking_id, configuration_id=configuration_id, slug=slug, client_id=client_id, delete_bookings_id_request=delete_bookings_id_request)
        print("The response of BookingsApi->delete_bookings_id:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling BookingsApi->delete_bookings_id: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **booking_id** | **str**| The ID of the booking object to access. | 
 **configuration_id** | **str**| The ID of the Configuration object used for calculating availability. Omit &#x60;configuration_id&#x60; when you use session authentication (&#x60;requires_session_auth: true&#x60;). The session identifies the Configuration. If you send &#x60;configuration_id&#x60; for a Configuration that requires session authentication, Nylas returns a &#x60;404&#x60; error. | [optional] 
 **slug** | **str**| The Configuration object slug. You can use this with the &#x60;client_id&#x60; instead of using the &#x60;configuration_id&#x60;. Omit &#x60;slug&#x60; when you use session authentication (&#x60;requires_session_auth: true&#x60;) or the &#x60;configuration_id&#x60;. If you send &#x60;slug&#x60; for a Configuration that requires session authentication, Nylas returns a &#x60;404&#x60; error. | [optional] 
 **client_id** | **str**| The client ID that was used to create the Configuration object. Required only if you&#39;re using &#x60;slug&#x60;. | [optional] 
 **delete_bookings_id_request** | [**DeleteBookingsIdRequest**](DeleteBookingsIdRequest.md)|  | [optional] 

### Return type

[**DeleteBookingsId200Response**](DeleteBookingsId200Response.md)

### Authorization

[SCHEDULER_SESSION_TOKEN](../README.md#SCHEDULER_SESSION_TOKEN)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | Delete Succeeded |  -  |
**400** | Bad Request |  -  |
**404** | Not Found |  -  |
**429** | Rate limited. The provider or Nylas throttled the request. If a provider throttles a request and says how long to wait, the &#x60;Retry-After&#x60; header gives that number of seconds. When the header is missing, retry with exponential backoff. See [429 rate limit errors by provider](/docs/api/errors/400-response/#429-rate-limit-errors-by-provider). |  * Retry-After - The number of seconds to wait before retrying, rounded up. Present only when the provider, or Nylas for an Agent Account send, said how long to wait. <br>  |
**504** | Provider Failure |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **get_bookings_id**
> InlineObject96 get_bookings_id(booking_id, configuration_id=configuration_id, slug=slug, client_id=client_id)

**Synchronous variant:** `get_bookings_id_sync(...)` — same parameters and return type, but blocks until completion instead of requiring `await`.

Return a booking

Returns the specified Booking object.

Nylas validates the provided session ID and uses it to retrieve the related
[Configuration object](/docs/reference/api/configurations/). If you created a public
Configuration, you don't need to include the `Authorization` request header with a session ID, but
you do need to pass the Configuration object ID as a query parameter.

### Example

* Bearer (Session ID) Authentication (SCHEDULER_SESSION_TOKEN):

```python
import nylas_python_sdk
from nylas_python_sdk.models.inline_object96 import InlineObject96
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

# Configure Bearer authorization (Session ID): SCHEDULER_SESSION_TOKEN
configuration = nylas_python_sdk.Configuration(
    access_token = os.environ["BEARER_TOKEN"]
)

# Enter a context with an instance of the API client
async with nylas_python_sdk.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = nylas_python_sdk.BookingsApi(api_client)
    booking_id = 'booking_id_example' # str | The ID of the booking object to access.
    configuration_id = 'configuration_id_example' # str | The ID of the Configuration object used for calculating availability. Omit `configuration_id` when you use session authentication (`requires_session_auth: true`). The session identifies the Configuration. If you send `configuration_id` for a Configuration that requires session authentication, Nylas returns a `404` error. (optional)
    slug = 'slug_example' # str | The Configuration object slug. You can use this with the `client_id` instead of using the `configuration_id`. Omit `slug` when you use session authentication (`requires_session_auth: true`) or the `configuration_id`. If you send `slug` for a Configuration that requires session authentication, Nylas returns a `404` error. (optional)
    client_id = 'client_id_example' # str | The client ID that was used to create the Configuration object. Required only if you're using `slug`. (optional)

    try:
        # Return a booking
        api_response = await api_instance.get_bookings_id(booking_id, configuration_id=configuration_id, slug=slug, client_id=client_id)
        print("The response of BookingsApi->get_bookings_id:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling BookingsApi->get_bookings_id: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **booking_id** | **str**| The ID of the booking object to access. | 
 **configuration_id** | **str**| The ID of the Configuration object used for calculating availability. Omit &#x60;configuration_id&#x60; when you use session authentication (&#x60;requires_session_auth: true&#x60;). The session identifies the Configuration. If you send &#x60;configuration_id&#x60; for a Configuration that requires session authentication, Nylas returns a &#x60;404&#x60; error. | [optional] 
 **slug** | **str**| The Configuration object slug. You can use this with the &#x60;client_id&#x60; instead of using the &#x60;configuration_id&#x60;. Omit &#x60;slug&#x60; when you use session authentication (&#x60;requires_session_auth: true&#x60;) or the &#x60;configuration_id&#x60;. If you send &#x60;slug&#x60; for a Configuration that requires session authentication, Nylas returns a &#x60;404&#x60; error. | [optional] 
 **client_id** | **str**| The client ID that was used to create the Configuration object. Required only if you&#39;re using &#x60;slug&#x60;. | [optional] 

### Return type

[**InlineObject96**](InlineObject96.md)

### Authorization

[SCHEDULER_SESSION_TOKEN](../README.md#SCHEDULER_SESSION_TOKEN)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | Create a new booking |  -  |
**400** | Bad Request |  -  |
**404** | Not Found |  -  |
**429** | Rate limited. The provider or Nylas throttled the request. If a provider throttles a request and says how long to wait, the &#x60;Retry-After&#x60; header gives that number of seconds. When the header is missing, retry with exponential backoff. See [429 rate limit errors by provider](/docs/api/errors/400-response/#429-rate-limit-errors-by-provider). |  * Retry-After - The number of seconds to wait before retrying, rounded up. Present only when the provider, or Nylas for an Agent Account send, said how long to wait. <br>  |
**504** | Provider Failure |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **patch_bookings_id**
> InlineObject96 patch_bookings_id(booking_id, configuration_id=configuration_id, slug=slug, client_id=client_id, patch_bookings_id_request=patch_bookings_id_request)

**Synchronous variant:** `patch_bookings_id_sync(...)` — same parameters and return type, but blocks until completion instead of requiring `await`.

Reschedule a booking

Reschedules the specified booking. Nylas also updates the associated event on the provider.

Nylas recommends against changing participants' email addresses while updating a booking, to avoid
confusion.

Nylas validates the provided session ID and uses it to retrieve the related
[Configuration object](/docs/reference/api/configurations/). If you created a public
Configuration, you don't need to include the `Authorization` request header with a session ID, but
you do need to pass the Configuration object ID as a query parameter.

When you make a `PATCH` request, Nylas replaces all data in the nested object with the information
included in your request. For more information, see
[Updating objects](/docs/reference/api/#updating-objects).

### Example

* Bearer (Session ID) Authentication (SCHEDULER_SESSION_TOKEN):

```python
import nylas_python_sdk
from nylas_python_sdk.models.inline_object96 import InlineObject96
from nylas_python_sdk.models.patch_bookings_id_request import PatchBookingsIdRequest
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

# Configure Bearer authorization (Session ID): SCHEDULER_SESSION_TOKEN
configuration = nylas_python_sdk.Configuration(
    access_token = os.environ["BEARER_TOKEN"]
)

# Enter a context with an instance of the API client
async with nylas_python_sdk.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = nylas_python_sdk.BookingsApi(api_client)
    booking_id = 'booking_id_example' # str | The ID of the booking object to access.
    configuration_id = 'configuration_id_example' # str | The ID of the Configuration object used for calculating availability. Omit `configuration_id` when you use session authentication (`requires_session_auth: true`). The session identifies the Configuration. If you send `configuration_id` for a Configuration that requires session authentication, Nylas returns a `404` error. (optional)
    slug = 'slug_example' # str | The Configuration object slug. You can use this with the `client_id` instead of using the `configuration_id`. Omit `slug` when you use session authentication (`requires_session_auth: true`) or the `configuration_id`. If you send `slug` for a Configuration that requires session authentication, Nylas returns a `404` error. (optional)
    client_id = 'client_id_example' # str | The client ID that was used to create the Configuration object. Required only if you're using `slug`. (optional)
    patch_bookings_id_request = nylas_python_sdk.PatchBookingsIdRequest() # PatchBookingsIdRequest |  (optional)

    try:
        # Reschedule a booking
        api_response = await api_instance.patch_bookings_id(booking_id, configuration_id=configuration_id, slug=slug, client_id=client_id, patch_bookings_id_request=patch_bookings_id_request)
        print("The response of BookingsApi->patch_bookings_id:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling BookingsApi->patch_bookings_id: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **booking_id** | **str**| The ID of the booking object to access. | 
 **configuration_id** | **str**| The ID of the Configuration object used for calculating availability. Omit &#x60;configuration_id&#x60; when you use session authentication (&#x60;requires_session_auth: true&#x60;). The session identifies the Configuration. If you send &#x60;configuration_id&#x60; for a Configuration that requires session authentication, Nylas returns a &#x60;404&#x60; error. | [optional] 
 **slug** | **str**| The Configuration object slug. You can use this with the &#x60;client_id&#x60; instead of using the &#x60;configuration_id&#x60;. Omit &#x60;slug&#x60; when you use session authentication (&#x60;requires_session_auth: true&#x60;) or the &#x60;configuration_id&#x60;. If you send &#x60;slug&#x60; for a Configuration that requires session authentication, Nylas returns a &#x60;404&#x60; error. | [optional] 
 **client_id** | **str**| The client ID that was used to create the Configuration object. Required only if you&#39;re using &#x60;slug&#x60;. | [optional] 
 **patch_bookings_id_request** | [**PatchBookingsIdRequest**](PatchBookingsIdRequest.md)|  | [optional] 

### Return type

[**InlineObject96**](InlineObject96.md)

### Authorization

[SCHEDULER_SESSION_TOKEN](../README.md#SCHEDULER_SESSION_TOKEN)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | Create a new booking |  -  |
**400** | Bad Request |  -  |
**404** | Not Found |  -  |
**429** | Rate limited. The provider or Nylas throttled the request. If a provider throttles a request and says how long to wait, the &#x60;Retry-After&#x60; header gives that number of seconds. When the header is missing, retry with exponential backoff. See [429 rate limit errors by provider](/docs/api/errors/400-response/#429-rate-limit-errors-by-provider). |  * Retry-After - The number of seconds to wait before retrying, rounded up. Present only when the provider, or Nylas for an Agent Account send, said how long to wait. <br>  |
**504** | Provider Failure |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **post_bookings**
> InlineObject96 post_bookings(timezone=timezone, configuration_id=configuration_id, slug=slug, client_id=client_id, booking_create=booking_create)

**Synchronous variant:** `post_bookings_sync(...)` — same parameters and return type, but blocks until completion instead of requiring `await`.

Book an event

Books an event with the participants listed in the session's
[Configuration object](/docs/reference/api/configurations/), using the details from the
Configuration. The `start_time` and `end_time` must correspond to a valid time slot returned by
the
[Scheduling Availability endpoint](/docs/reference/api/availability/get-availability/)
using the same Configuration.

Nylas validates the session ID and uses it to retrieve the related Configuration object. If you
created a public Configuration, you don't need to include the `Authorization` request header with
a session ID, but you do need to pass the Configuration object ID as a query parameter.

### Example

* Bearer (Session ID) Authentication (SCHEDULER_SESSION_TOKEN):

```python
import nylas_python_sdk
from nylas_python_sdk.models.booking_create import BookingCreate
from nylas_python_sdk.models.inline_object96 import InlineObject96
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

# Configure Bearer authorization (Session ID): SCHEDULER_SESSION_TOKEN
configuration = nylas_python_sdk.Configuration(
    access_token = os.environ["BEARER_TOKEN"]
)

# Enter a context with an instance of the API client
async with nylas_python_sdk.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = nylas_python_sdk.BookingsApi(api_client)
    timezone = 'timezone_example' # str | The timezone to use for the booking. If not provided, Nylas uses the timezone from the Configuration object. (optional)
    configuration_id = 'configuration_id_example' # str | The ID of the Configuration object whose settings are used for the booking. Omit `configuration_id` when you use session authentication (`requires_session_auth: true`). The session identifies the Configuration. If you send `configuration_id` for a Configuration that requires session authentication, Nylas returns a `404` error. (optional)
    slug = 'slug_example' # str | The Configuration object slug. You can use this with the `client_id` instead of using the `configuration_id`. Omit `slug` when you use session authentication (`requires_session_auth: true`) or the `configuration_id`. If you send `slug` for a Configuration that requires session authentication, Nylas returns a `404` error. (optional)
    client_id = 'client_id_example' # str | The client ID that was used to create the Configuration object. `client_id` is required only if you're using `slug`. (optional)
    booking_create = {start_time=1708714800, end_time=1708722000, participants=[{email=user@example.com}], guest={name=Guest, email=guest@example.com}} # BookingCreate |  (optional)

    try:
        # Book an event
        api_response = await api_instance.post_bookings(timezone=timezone, configuration_id=configuration_id, slug=slug, client_id=client_id, booking_create=booking_create)
        print("The response of BookingsApi->post_bookings:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling BookingsApi->post_bookings: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **timezone** | **str**| The timezone to use for the booking. If not provided, Nylas uses the timezone from the Configuration object. | [optional] 
 **configuration_id** | **str**| The ID of the Configuration object whose settings are used for the booking. Omit &#x60;configuration_id&#x60; when you use session authentication (&#x60;requires_session_auth: true&#x60;). The session identifies the Configuration. If you send &#x60;configuration_id&#x60; for a Configuration that requires session authentication, Nylas returns a &#x60;404&#x60; error. | [optional] 
 **slug** | **str**| The Configuration object slug. You can use this with the &#x60;client_id&#x60; instead of using the &#x60;configuration_id&#x60;. Omit &#x60;slug&#x60; when you use session authentication (&#x60;requires_session_auth: true&#x60;) or the &#x60;configuration_id&#x60;. If you send &#x60;slug&#x60; for a Configuration that requires session authentication, Nylas returns a &#x60;404&#x60; error. | [optional] 
 **client_id** | **str**| The client ID that was used to create the Configuration object. &#x60;client_id&#x60; is required only if you&#39;re using &#x60;slug&#x60;. | [optional] 
 **booking_create** | [**BookingCreate**](BookingCreate.md)|  | [optional] 

### Return type

[**InlineObject96**](InlineObject96.md)

### Authorization

[SCHEDULER_SESSION_TOKEN](../README.md#SCHEDULER_SESSION_TOKEN)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | Create a new booking |  -  |
**400** | Bad Request |  -  |
**404** | Not Found |  -  |
**429** | Rate limited. The provider or Nylas throttled the request. If a provider throttles a request and says how long to wait, the &#x60;Retry-After&#x60; header gives that number of seconds. When the header is missing, retry with exponential backoff. See [429 rate limit errors by provider](/docs/api/errors/400-response/#429-rate-limit-errors-by-provider). |  * Retry-After - The number of seconds to wait before retrying, rounded up. Present only when the provider, or Nylas for an Agent Account send, said how long to wait. <br>  |
**504** | Provider Failure |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **put_bookings_id**
> InlineObject97 put_bookings_id(booking_id, configuration_id=configuration_id, slug=slug, client_id=client_id, booking_confirm=booking_confirm)

**Synchronous variant:** `put_bookings_id_sync(...)` — same parameters and return type, but blocks until completion instead of requiring `await`.

Confirm a booking

Confirms or cancels the specified pending booking. Nylas also updates the associated event on the
provider.

Nylas validates the provided session ID and uses it to retrieve the related
[Configuration object](/docs/reference/api/configurations/). If you created a public
Configuration, you don't need to include the `Authorization` request header with a session ID, but
you do need to pass the Configuration object ID as a query parameter.

When you make a `PUT` request, Nylas replaces all data in the nested object with the information
included in your request. For more information, see
[Updating objects](/docs/reference/api/#updating-objects).

### Example

* Bearer (Session ID) Authentication (SCHEDULER_SESSION_TOKEN):

```python
import nylas_python_sdk
from nylas_python_sdk.models.booking_confirm import BookingConfirm
from nylas_python_sdk.models.inline_object97 import InlineObject97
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

# Configure Bearer authorization (Session ID): SCHEDULER_SESSION_TOKEN
configuration = nylas_python_sdk.Configuration(
    access_token = os.environ["BEARER_TOKEN"]
)

# Enter a context with an instance of the API client
async with nylas_python_sdk.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = nylas_python_sdk.BookingsApi(api_client)
    booking_id = 'booking_id_example' # str | The ID of the booking object to access.
    configuration_id = 'configuration_id_example' # str | The ID of the Configuration object used for calculating availability. Omit `configuration_id` when you use session authentication (`requires_session_auth: true`). The session identifies the Configuration. If you send `configuration_id` for a Configuration that requires session authentication, Nylas returns a `404` error. (optional)
    slug = 'slug_example' # str | The Configuration object slug. You can use this with the `client_id` instead of using the `configuration_id`. Omit `slug` when you use session authentication (`requires_session_auth: true`) or the `configuration_id`. If you send `slug` for a Configuration that requires session authentication, Nylas returns a `404` error. (optional)
    client_id = 'client_id_example' # str | The client ID that was used to create the Configuration object. Required only if you're using `slug`. (optional)
    booking_confirm = {salt=-zgLLAuk_qtcsw, status=cancelled, cancellation_reason=I am no longer available at this time.} # BookingConfirm |  (optional)

    try:
        # Confirm a booking
        api_response = await api_instance.put_bookings_id(booking_id, configuration_id=configuration_id, slug=slug, client_id=client_id, booking_confirm=booking_confirm)
        print("The response of BookingsApi->put_bookings_id:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling BookingsApi->put_bookings_id: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **booking_id** | **str**| The ID of the booking object to access. | 
 **configuration_id** | **str**| The ID of the Configuration object used for calculating availability. Omit &#x60;configuration_id&#x60; when you use session authentication (&#x60;requires_session_auth: true&#x60;). The session identifies the Configuration. If you send &#x60;configuration_id&#x60; for a Configuration that requires session authentication, Nylas returns a &#x60;404&#x60; error. | [optional] 
 **slug** | **str**| The Configuration object slug. You can use this with the &#x60;client_id&#x60; instead of using the &#x60;configuration_id&#x60;. Omit &#x60;slug&#x60; when you use session authentication (&#x60;requires_session_auth: true&#x60;) or the &#x60;configuration_id&#x60;. If you send &#x60;slug&#x60; for a Configuration that requires session authentication, Nylas returns a &#x60;404&#x60; error. | [optional] 
 **client_id** | **str**| The client ID that was used to create the Configuration object. Required only if you&#39;re using &#x60;slug&#x60;. | [optional] 
 **booking_confirm** | [**BookingConfirm**](BookingConfirm.md)|  | [optional] 

### Return type

[**InlineObject97**](InlineObject97.md)

### Authorization

[SCHEDULER_SESSION_TOKEN](../README.md#SCHEDULER_SESSION_TOKEN)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | Booking confirmed or cancelled |  -  |
**400** | Bad Request |  -  |
**404** | Not Found |  -  |
**429** | Rate limited. The provider or Nylas throttled the request. If a provider throttles a request and says how long to wait, the &#x60;Retry-After&#x60; header gives that number of seconds. When the header is missing, retry with exponential backoff. See [429 rate limit errors by provider](/docs/api/errors/400-response/#429-rate-limit-errors-by-provider). |  * Retry-After - The number of seconds to wait before retrying, rounded up. Present only when the provider, or Nylas for an Agent Account send, said how long to wait. <br>  |
**504** | Provider Failure |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

