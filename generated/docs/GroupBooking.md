# GroupBooking

Settings for the group booking.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**booking_type** | **str** | The booking type. Group Configurations support &#x60;booking&#x60; only, and follow the [standard booking flow](/docs/v3/scheduler/customize-booking-flows/). | [optional] [default to 'booking']
**calendar_id** | **str** | The ID of the calendar on which the group event is created. Nylas doesn&#39;t support read-only calendars. | 
**default_capacity** | **int** | The default maximum number of attendees for each group event. The maximum is &#x60;500&#x60; for Google, Microsoft, virtual calendar, and Agent Account grants, and &#x60;300&#x60; for EWS and iCloud grants. | [optional] [default to 50]
**disable_emails** | **bool** | When &#x60;true&#x60;, Nylas doesn&#39;t send email notifications when an event is booked, cancelled, or rescheduled. When &#x60;null&#x60;, the default behavior applies (emails are sent). | [optional] [default to False]
**reminders** | [**List[GroupConfigurationGroupBookingRemindersInner]**](GroupConfigurationGroupBookingRemindersInner.md) | A list of reminders for the event. | [optional] 

## Example

```python
from nylas_python_sdk.models.group_booking import GroupBooking

# TODO update the JSON string below
json = "{}"
# create an instance of GroupBooking from a JSON string
group_booking_instance = GroupBooking.from_json(json)
# print the JSON string representation of the object
print(GroupBooking.to_json())

# convert the object into a dict
group_booking_dict = group_booking_instance.to_dict()
# create an instance of GroupBooking from a dict
group_booking_from_dict = GroupBooking.from_dict(group_booking_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


