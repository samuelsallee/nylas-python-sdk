# ConfigurationEventBookingRemindersInner


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**email_subject** | **str** | (Email reminders only) The subject line of the email reminder. | [optional] 
**minutes_before_event** | **int** | The number of minutes before the event to send the reminder. Must be a multiple of 5. | 
**recipient** | **str** | (Email reminders only) Who should receive the reminder. | [optional] [default to 'all']
**type** | **str** | The reminder type. | 

## Example

```python
from nylas_python_sdk.models.configuration_event_booking_reminders_inner import ConfigurationEventBookingRemindersInner

# TODO update the JSON string below
json = "{}"
# create an instance of ConfigurationEventBookingRemindersInner from a JSON string
configuration_event_booking_reminders_inner_instance = ConfigurationEventBookingRemindersInner.from_json(json)
# print the JSON string representation of the object
print(ConfigurationEventBookingRemindersInner.to_json())

# convert the object into a dict
configuration_event_booking_reminders_inner_dict = configuration_event_booking_reminders_inner_instance.to_dict()
# create an instance of ConfigurationEventBookingRemindersInner from a dict
configuration_event_booking_reminders_inner_from_dict = ConfigurationEventBookingRemindersInner.from_dict(configuration_event_booking_reminders_inner_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


