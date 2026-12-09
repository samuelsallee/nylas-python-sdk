# InlineObject87AllOfDataInner


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**appearance** | **str** |  | [optional] 
**availability** | [**StandardConfigurationAvailability**](StandardConfigurationAvailability.md) |  | 
**event_booking** | [**StandardConfigurationEventBooking**](StandardConfigurationEventBooking.md) |  | 
**booking_url** | **str** | The URL of the hosted Scheduling Page for the Configuration. Nylas omits this field when the Configuration has no &#x60;slug&#x60; or when &#x60;requires_session_auth&#x60; is &#x60;true&#x60;. | [optional] 
**id** | **str** | The group Configuration ID. | [optional] 
**name** | **str** | The name of the Scheduling Page. | [optional] 
**participants** | [**List[StandardConfigurationParticipantsInner]**](StandardConfigurationParticipantsInner.md) | A list of participants included in the scheduled event. | 
**requires_session_auth** | **bool** | When &#x60;true&#x60;, the scheduling Availability and Bookings endpoints require a valid session ID to authenticate requests using the Configuration. This field may be &#x60;null&#x60; if not explicitly set; treat &#x60;null&#x60; the same as &#x60;false&#x60;. | [optional] 
**scheduler** | [**GroupConfigurationScheduler**](GroupConfigurationScheduler.md) |  | [optional] 
**slug** | **str** | The group Configuration slug. You can use this instead of the &#x60;configuration_id&#x60; when making requests to other Scheduling endpoints. This field may be &#x60;null&#x60; if no slug has been set. | [optional] 
**group_booking** | [**GroupConfigurationGroupBooking**](GroupConfigurationGroupBooking.md) |  | 
**type** | **str** | The booking type for the Scheduling Page. For group Configurations, this is always &#x60;group&#x60;. | 

## Example

```python
from nylas_python_sdk.models.inline_object87_all_of_data_inner import InlineObject87AllOfDataInner

# TODO update the JSON string below
json = "{}"
# create an instance of InlineObject87AllOfDataInner from a JSON string
inline_object87_all_of_data_inner_instance = InlineObject87AllOfDataInner.from_json(json)
# print the JSON string representation of the object
print(InlineObject87AllOfDataInner.to_json())

# convert the object into a dict
inline_object87_all_of_data_inner_dict = inline_object87_all_of_data_inner_instance.to_dict()
# create an instance of InlineObject87AllOfDataInner from a dict
inline_object87_all_of_data_inner_from_dict = InlineObject87AllOfDataInner.from_dict(inline_object87_all_of_data_inner_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


