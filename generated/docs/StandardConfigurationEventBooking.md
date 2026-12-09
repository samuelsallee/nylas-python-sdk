# StandardConfigurationEventBooking

An object containing details about the booking.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**booking_type** | **str** | The booking type. | [optional] 
**disable_emails** | **bool** | When &#x60;true&#x60;, Nylas doesn&#39;t send email notifications when an event is booked, cancelled, or rescheduled. When &#x60;null&#x60;, the default behavior applies (emails are sent). | [optional] 
**conferencing** | [**EventConferencingRequest**](EventConferencingRequest.md) |  | [optional] 
**description** | **str** | The description of the event. | [optional] 
**hide_participants** | **bool** | When &#x60;true&#x60;, Nylas creates the event with &#x60;hide_participants&#x3D;true&#x60;, so the host can see who&#39;s on the event but the guests cannot. When &#x60;null&#x60;, the default behavior applies (participants are visible). | [optional] 
**location** | **str** | The location of the event. | [optional] 
**notify_participants** | **bool** | When &#x60;true&#x60;, the calendar provider sends notifications to participants when the event is created, updated, or deleted. Microsoft grants ignore this flag and always notify participants. This field may be &#x60;null&#x60; if not explicitly set on the configuration; treat &#x60;null&#x60; the same as &#x60;false&#x60;. | [optional] 
**reminders** | [**List[StandardConfigurationEventBookingRemindersInner]**](StandardConfigurationEventBookingRemindersInner.md) | A list of reminders for the event. | [optional] 
**timezone** | **str** | The event&#39;s timezone as an [IANA-formatted](https://en.wikipedia.org/wiki/Tz_database) string. | [optional] 
**title** | **str** | The event title. | [optional] 

## Example

```python
from nylas_python_sdk.models.standard_configuration_event_booking import StandardConfigurationEventBooking

# TODO update the JSON string below
json = "{}"
# create an instance of StandardConfigurationEventBooking from a JSON string
standard_configuration_event_booking_instance = StandardConfigurationEventBooking.from_json(json)
# print the JSON string representation of the object
print(StandardConfigurationEventBooking.to_json())

# convert the object into a dict
standard_configuration_event_booking_dict = standard_configuration_event_booking_instance.to_dict()
# create an instance of StandardConfigurationEventBooking from a dict
standard_configuration_event_booking_from_dict = StandardConfigurationEventBooking.from_dict(standard_configuration_event_booking_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


