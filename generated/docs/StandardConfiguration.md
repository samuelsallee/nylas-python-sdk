# StandardConfiguration

Single-host configuration for one-on-one bookings.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**appearance** | **str** |  | [optional] 
**availability** | [**StandardConfigurationAvailability**](StandardConfigurationAvailability.md) |  | 
**event_booking** | [**StandardConfigurationEventBooking**](StandardConfigurationEventBooking.md) |  | 
**booking_url** | **str** | The URL of the hosted Scheduling Page for the Configuration. Nylas omits this field when the Configuration has no &#x60;slug&#x60; or when &#x60;requires_session_auth&#x60; is &#x60;true&#x60;. | [optional] 
**id** | **str** | The Configuration ID. | [optional] 
**name** | **str** | The name of the Scheduling Page. | [optional] 
**participants** | [**List[StandardConfigurationParticipantsInner]**](StandardConfigurationParticipantsInner.md) | A list of participants included in the scheduled event. | 
**requires_session_auth** | **bool** | When &#x60;true&#x60;, the scheduling Availability and Bookings endpoints require a valid session ID to authenticate requests using the Configuration. This field may be &#x60;null&#x60; if not explicitly set; treat &#x60;null&#x60; the same as &#x60;false&#x60;. | [optional] 
**scheduler** | [**StandardConfigurationScheduler**](StandardConfigurationScheduler.md) |  | [optional] 
**slug** | **str** | The Configuration slug. You can use this instead of the &#x60;configuration_id&#x60; when making requests to other Scheduling endpoints. This field may be &#x60;null&#x60; if no slug has been set. | [optional] 

## Example

```python
from nylas_python_sdk.models.standard_configuration import StandardConfiguration

# TODO update the JSON string below
json = "{}"
# create an instance of StandardConfiguration from a JSON string
standard_configuration_instance = StandardConfiguration.from_json(json)
# print the JSON string representation of the object
print(StandardConfiguration.to_json())

# convert the object into a dict
standard_configuration_dict = standard_configuration_instance.to_dict()
# create an instance of StandardConfiguration from a dict
standard_configuration_from_dict = StandardConfiguration.from_dict(standard_configuration_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


