# StandardConfigurationEventBookingRemindersInner


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**minutes_before_event** | **int** | The number of minutes before the event to send the reminder. | [optional] 
**recipient** | **str** | (Email reminders only) Who should receive the reminder. | [optional] 
**type** | **str** | The reminder type. | [optional] 

## Example

```python
from nylas_python_sdk.models.standard_configuration_event_booking_reminders_inner import StandardConfigurationEventBookingRemindersInner

# TODO update the JSON string below
json = "{}"
# create an instance of StandardConfigurationEventBookingRemindersInner from a JSON string
standard_configuration_event_booking_reminders_inner_instance = StandardConfigurationEventBookingRemindersInner.from_json(json)
# print the JSON string representation of the object
print(StandardConfigurationEventBookingRemindersInner.to_json())

# convert the object into a dict
standard_configuration_event_booking_reminders_inner_dict = standard_configuration_event_booking_reminders_inner_instance.to_dict()
# create an instance of StandardConfigurationEventBookingRemindersInner from a dict
standard_configuration_event_booking_reminders_inner_from_dict = StandardConfigurationEventBookingRemindersInner.from_dict(standard_configuration_event_booking_reminders_inner_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


