# StandardConfigurationParticipantsInnerBooking

The participant's booking data.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**calendar_id** | **str** | The ID of the calendar the event was created on. | [optional] 

## Example

```python
from nylas_python_sdk.models.standard_configuration_participants_inner_booking import StandardConfigurationParticipantsInnerBooking

# TODO update the JSON string below
json = "{}"
# create an instance of StandardConfigurationParticipantsInnerBooking from a JSON string
standard_configuration_participants_inner_booking_instance = StandardConfigurationParticipantsInnerBooking.from_json(json)
# print the JSON string representation of the object
print(StandardConfigurationParticipantsInnerBooking.to_json())

# convert the object into a dict
standard_configuration_participants_inner_booking_dict = standard_configuration_participants_inner_booking_instance.to_dict()
# create an instance of StandardConfigurationParticipantsInnerBooking from a dict
standard_configuration_participants_inner_booking_from_dict = StandardConfigurationParticipantsInnerBooking.from_dict(standard_configuration_participants_inner_booking_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


