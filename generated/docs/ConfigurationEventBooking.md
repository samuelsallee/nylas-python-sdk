# ConfigurationEventBooking


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**booking_type** | **str** | The booking type. If set to &#x60;booking&#x60;, Scheduler follows the [standard booking flow](/docs/v3/scheduler/customize-booking-flows/).  If set to &#x60;organizer-confirmation&#x60;, Scheduler creates an event marked \&quot;Pending\&quot; in the organizer&#39;s calendar and sends a confirmation request email to the organizer. The confirmation request email includes a link to a page where the organizer can confirm or cancel the booking. | [optional] [default to 'booking']
**conferencing** | [**EventConferencingRequest**](EventConferencingRequest.md) |  | [optional] 
**description** | **str** | The description of the event. | [optional] 
**disable_emails** | **bool** | When &#x60;true&#x60;, Nylas doesn&#39;t send email notifications when an event is booked, cancelled, or rescheduled. When &#x60;null&#x60;, the default behavior applies (emails are sent). | [optional] [default to False]
**hide_participants** | **bool** | When &#x60;true&#x60;, Nylas creates the event with &#x60;hide_participants&#x3D;true&#x60;, so the host can see who&#39;s on the event but the guests cannot. When &#x60;null&#x60;, the default behavior applies (participants are visible). | [optional] [default to False]
**location** | **str** | The location of the event. | [optional] 
**notify_participants** | **bool** | When &#x60;true&#x60;, the calendar provider sends notifications to participants when the event is created, updated, or deleted. Microsoft grants ignore this flag and always notify participants. This field may be &#x60;null&#x60; if not explicitly set on the configuration; treat &#x60;null&#x60; the same as &#x60;false&#x60; (the default behavior). | [optional] [default to False]
**reminders** | [**List[ConfigurationEventBookingRemindersInner]**](ConfigurationEventBookingRemindersInner.md) |  | [optional] 
**timezone** | **str** | The timezone Nylas uses to display times in confirmation messages and reminders. This must be an [IANA-formatted string](https://en.wikipedia.org/wiki/Tz_database). | [optional] 
**title** | **str** | The title of the event. | 

## Example

```python
from nylas_python_sdk.models.configuration_event_booking import ConfigurationEventBooking

# TODO update the JSON string below
json = "{}"
# create an instance of ConfigurationEventBooking from a JSON string
configuration_event_booking_instance = ConfigurationEventBooking.from_json(json)
# print the JSON string representation of the object
print(ConfigurationEventBooking.to_json())

# convert the object into a dict
configuration_event_booking_dict = configuration_event_booking_instance.to_dict()
# create an instance of ConfigurationEventBooking from a dict
configuration_event_booking_from_dict = ConfigurationEventBooking.from_dict(configuration_event_booking_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


