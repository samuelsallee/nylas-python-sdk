# BookingConfirmedData


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**booking_id** | **str** | The unique ID of the booking. | [optional] 
**booking_ref** | **str** | The booking reference. Nylas uses it in rescheduling and cancellation URLs. | [optional] 
**calendar_id** | **str** | The ID of the organizer&#39;s calendar that holds the event. Nylas omits this field when the organizer has no booking calendar. | [optional] 
**conferencing** | [**EventConferencingResponse**](EventConferencingResponse.md) | The conferencing details of the event. Nylas returns this field only when it&#39;s enabled for your application and the event has conferencing details. | [optional] 
**description** | **str** | A brief description of the event. | [optional] 
**event_id** | **str** | The event ID associated with the booking. | [optional] 
**location** | **str** | The location of the event. This is an empty string when the event has no location. | [optional] 
**notetaker_id** | **str** | The ID of the Notetaker associated with the booking. Nylas omits this field when the booking has no Notetaker. | [optional] 
**organizer** | [**BookingConfirmedDataOrganizer**](BookingConfirmedDataOrganizer.md) |  | [optional] 
**status** | **str** | The status of the booking. | [optional] 
**title** | **str** | The title of the event. | [optional] 

## Example

```python
from nylas_python_sdk.models.booking_confirmed_data import BookingConfirmedData

# TODO update the JSON string below
json = "{}"
# create an instance of BookingConfirmedData from a JSON string
booking_confirmed_data_instance = BookingConfirmedData.from_json(json)
# print the JSON string representation of the object
print(BookingConfirmedData.to_json())

# convert the object into a dict
booking_confirmed_data_dict = booking_confirmed_data_instance.to_dict()
# create an instance of BookingConfirmedData from a dict
booking_confirmed_data_from_dict = BookingConfirmedData.from_dict(booking_confirmed_data_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


