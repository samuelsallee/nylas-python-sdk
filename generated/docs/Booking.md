# Booking


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**booking_id** | **str** | The unique ID of the booking. | 
**event_id** | **str** | The unique ID of the event object associated with the booking. | 
**calendar_id** | **str** | The ID of the organizer&#39;s calendar that holds the event. Nylas omits this field when the organizer has no booking calendar. | [optional] 
**title** | **str** | The title of the event. | 
**location** | **str** | The location of the event. This is an empty string when the event has no location. | [optional] 
**booking_ref** | **str** | The booking reference. Nylas uses it in rescheduling and cancellation URLs. | [optional] 
**organizer** | [**BookingOrganizer**](BookingOrganizer.md) |  | 
**status** | **str** | The current status of the booking. | 
**description** | **str** | The description of the event. | [optional] 
**notetaker_id** | **str** | The ID of the Notetaker associated with the booking. Nylas omits this field when the booking has no Notetaker. | [optional] 
**conferencing** | [**EventConferencingResponse**](EventConferencingResponse.md) | The conferencing details of the event. Nylas returns this field only when it&#39;s enabled for your application and the event has conferencing details. Reschedule responses don&#39;t include it. | [optional] 

## Example

```python
from nylas_python_sdk.models.booking import Booking

# TODO update the JSON string below
json = "{}"
# create an instance of Booking from a JSON string
booking_instance = Booking.from_json(json)
# print the JSON string representation of the object
print(Booking.to_json())

# convert the object into a dict
booking_dict = booking_instance.to_dict()
# create an instance of Booking from a dict
booking_from_dict = Booking.from_dict(booking_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


