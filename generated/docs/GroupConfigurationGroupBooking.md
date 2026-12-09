# GroupConfigurationGroupBooking

An object containing details about the group booking.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**booking_type** | **str** | The booking type. | [optional] 
**calendar_id** | **str** | The ID of the calendar on which the group event is created. | [optional] 
**default_capacity** | **int** | The default capacity for the booking. | [optional] 
**disable_emails** | **bool** | When &#x60;true&#x60;, Nylas doesn&#39;t send email notifications when an event is booked, cancelled, or rescheduled. When &#x60;null&#x60;, the default behavior applies (emails are sent). | [optional] 
**reminders** | [**List[StandardConfigurationEventBookingRemindersInner]**](StandardConfigurationEventBookingRemindersInner.md) | A list of reminders for the event. | [optional] 

## Example

```python
from nylas_python_sdk.models.group_configuration_group_booking import GroupConfigurationGroupBooking

# TODO update the JSON string below
json = "{}"
# create an instance of GroupConfigurationGroupBooking from a JSON string
group_configuration_group_booking_instance = GroupConfigurationGroupBooking.from_json(json)
# print the JSON string representation of the object
print(GroupConfigurationGroupBooking.to_json())

# convert the object into a dict
group_configuration_group_booking_dict = group_configuration_group_booking_instance.to_dict()
# create an instance of GroupConfigurationGroupBooking from a dict
group_configuration_group_booking_from_dict = GroupConfigurationGroupBooking.from_dict(group_configuration_group_booking_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


