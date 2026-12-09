# nylas_python_sdk.AvailabilityApi

All URIs are relative to *https://api.us.nylas.com*

Method | HTTP request | Description
------------- | ------------- | -------------
[**get_availability**](AvailabilityApi.md#get_availability) | **GET** /v3/scheduling/availability | Get availability


# **get_availability**
> InlineObject95 get_availability(start_time, end_time, configuration_id=configuration_id, slug=slug, client_id=client_id, booking_id=booking_id)

**Synchronous variant:** `get_availability_sync(...)` — same parameters and return type, but blocks until completion instead of requiring `await`.

Get availability

Gets available time slots within the given time range, using the rules defined in the specified
Configuration object. If the Configuration `type` is `group`, Nylas returns only valid group events
within the time range, including recurring events.

Nylas validates the provided session ID and uses it to retrieve the related
[Configuration object](/docs/reference/api/configurations/). If you created a public
Configuration, you don't need to include the `Authorization` request header with a session ID, but
you do need to pass the Configuration object ID as a query parameter.

### Example

* Bearer (Session ID) Authentication (SCHEDULER_SESSION_TOKEN):

```python
import nylas_python_sdk
from nylas_python_sdk.models.inline_object95 import InlineObject95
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
    api_instance = nylas_python_sdk.AvailabilityApi(api_client)
    start_time = 56 # int | The time from which to check availability, in seconds using the Unix timestamp format.
    end_time = 56 # int | The time until which to check availability, in seconds using the Unix timestamp format. Must be after `start_time` and no more than 732 days after it.
    configuration_id = 'configuration_id_example' # str | The ID of the Configuration object used for calculating availability. Omit `configuration_id` when you use session authentication (`requires_session_auth: true`). The session identifies the Configuration. If you send `configuration_id` for a Configuration that requires session authentication, Nylas returns a `404` error. (optional)
    slug = 'slug_example' # str | The Configuration object slug. You can use this with the `client_id` instead of using the `configuration_id`. Omit `slug` when you use session authentication (`requires_session_auth: true`) or the `configuration_id`. If you send `slug` for a Configuration that requires session authentication, Nylas returns a `404` error. (optional)
    client_id = 'client_id_example' # str | The client ID that was used to create the Configuration object. Required only if you're using `slug`. (optional)
    booking_id = 'booking_id_example' # str | The ID of the booking to reschedule, if you're checking availability to reschedule a round-robin booking. Required only if `availability_method` is `max-fairness` or `max-availability`. See [Retrieve booking IDs](/docs/v3/scheduler/retrieve-booking-ids/) for more information. (optional)

    try:
        # Get availability
        api_response = await api_instance.get_availability(start_time, end_time, configuration_id=configuration_id, slug=slug, client_id=client_id, booking_id=booking_id)
        print("The response of AvailabilityApi->get_availability:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling AvailabilityApi->get_availability: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **start_time** | **int**| The time from which to check availability, in seconds using the Unix timestamp format. | 
 **end_time** | **int**| The time until which to check availability, in seconds using the Unix timestamp format. Must be after &#x60;start_time&#x60; and no more than 732 days after it. | 
 **configuration_id** | **str**| The ID of the Configuration object used for calculating availability. Omit &#x60;configuration_id&#x60; when you use session authentication (&#x60;requires_session_auth: true&#x60;). The session identifies the Configuration. If you send &#x60;configuration_id&#x60; for a Configuration that requires session authentication, Nylas returns a &#x60;404&#x60; error. | [optional] 
 **slug** | **str**| The Configuration object slug. You can use this with the &#x60;client_id&#x60; instead of using the &#x60;configuration_id&#x60;. Omit &#x60;slug&#x60; when you use session authentication (&#x60;requires_session_auth: true&#x60;) or the &#x60;configuration_id&#x60;. If you send &#x60;slug&#x60; for a Configuration that requires session authentication, Nylas returns a &#x60;404&#x60; error. | [optional] 
 **client_id** | **str**| The client ID that was used to create the Configuration object. Required only if you&#39;re using &#x60;slug&#x60;. | [optional] 
 **booking_id** | **str**| The ID of the booking to reschedule, if you&#39;re checking availability to reschedule a round-robin booking. Required only if &#x60;availability_method&#x60; is &#x60;max-fairness&#x60; or &#x60;max-availability&#x60;. See [Retrieve booking IDs](/docs/v3/scheduler/retrieve-booking-ids/) for more information. | [optional] 

### Return type

[**InlineObject95**](InlineObject95.md)

### Authorization

[SCHEDULER_SESSION_TOKEN](../README.md#SCHEDULER_SESSION_TOKEN)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | Return availability |  -  |
**400** | Bad Request |  -  |
**404** | Not Found |  -  |
**429** | Rate limited. The provider or Nylas throttled the request. If a provider throttles a request and says how long to wait, the &#x60;Retry-After&#x60; header gives that number of seconds. When the header is missing, retry with exponential backoff. See [429 rate limit errors by provider](/docs/api/errors/400-response/#429-rate-limit-errors-by-provider). |  * Retry-After - The number of seconds to wait before retrying, rounded up. Present only when the provider, or Nylas for an Agent Account send, said how long to wait. <br>  |
**504** | Provider Failure |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

