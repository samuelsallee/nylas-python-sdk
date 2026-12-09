# GroupConfigurationGroupBookingRemindersInner


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**email_subject** | **str** | (Email reminders only) The subject line for the email reminder. | [optional] 
**minutes_before_event** | **int** | The number of minutes before the event to send the reminder. | 
**recipient** | **str** | (Email reminders only) Who should receive the email reminder. | [optional] 
**type** | **str** | The reminder type. | 

## Example

```python
from nylas_python_sdk.models.group_configuration_group_booking_reminders_inner import GroupConfigurationGroupBookingRemindersInner

# TODO update the JSON string below
json = "{}"
# create an instance of GroupConfigurationGroupBookingRemindersInner from a JSON string
group_configuration_group_booking_reminders_inner_instance = GroupConfigurationGroupBookingRemindersInner.from_json(json)
# print the JSON string representation of the object
print(GroupConfigurationGroupBookingRemindersInner.to_json())

# convert the object into a dict
group_configuration_group_booking_reminders_inner_dict = group_configuration_group_booking_reminders_inner_instance.to_dict()
# create an instance of GroupConfigurationGroupBookingRemindersInner from a dict
group_configuration_group_booking_reminders_inner_from_dict = GroupConfigurationGroupBookingRemindersInner.from_dict(group_configuration_group_booking_reminders_inner_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


