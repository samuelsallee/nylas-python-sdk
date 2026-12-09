# BookingCreate


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**start_time** | **int** | The event&#39;s start time, in seconds using the Unix timestamp format. | 
**end_time** | **int** | The event&#39;s end time, in seconds using the Unix timestamp format. | 
**event_id** | **str** | (Group Configurations only, required) The ID of the existing group event the guest is joining. Use the &#x60;event_id&#x60; from the time slot returned by [Get availability](/docs/reference/api/availability/get-availability/). Without it, the request returns &#x60;Event not found&#x60;.  For a recurring group event, this is the ID of the occurrence being booked, not the ID of the recurring series. Pass the series ID in &#x60;master_id&#x60;. | [optional] 
**master_id** | **str** | (Group Configurations only, required for recurring group events) The ID of the recurring series that the occurrence in &#x60;event_id&#x60; belongs to. Use the &#x60;master_id&#x60; from the same time slot as &#x60;event_id&#x60;. Omit it for non-recurring group events. | [optional] 
**calendar_id** | **str** | (Group Configurations only, required) The ID of the calendar that holds the group event. Use the &#x60;calendar_id&#x60; from the same time slot as &#x60;event_id&#x60;. | [optional] 
**participants** | [**List[BookingCreateParticipantsInner]**](BookingCreateParticipantsInner.md) | An array of objects that include a list of participant email addresses from the Configuration object to include in the booking. If not provided, Nylas includes all participants from the Configuration object. | [optional] 
**guest** | [**BookingCreateGuest**](BookingCreateGuest.md) |  | 
**timezone** | **str** | The guest&#39;s timezone, used in email notifications. If not provided, Nylas uses the timezone from the [Configuration object](/docs/reference/api/configurations/). | [optional] 
**email_language** | **str** | The language of the guest email notifications. If you send a value that isn&#39;t in the list, Nylas uses &#x60;en&#x60;. | [optional] [default to 'en']
**additional_guests** | [**List[BookingCreateAdditionalGuestsInner]**](BookingCreateAdditionalGuestsInner.md) | An array of objects that include a list of additional guest email addresses to include in the booking. | [optional] 
**additional_fields** | **Dict[str, str]** | A dictionary of additional field keys mapped to the values populated by the guest in the booking form. | [optional] 

## Example

```python
from nylas_python_sdk.models.booking_create import BookingCreate

# TODO update the JSON string below
json = "{}"
# create an instance of BookingCreate from a JSON string
booking_create_instance = BookingCreate.from_json(json)
# print the JSON string representation of the object
print(BookingCreate.to_json())

# convert the object into a dict
booking_create_dict = booking_create_instance.to_dict()
# create an instance of BookingCreate from a dict
booking_create_from_dict = BookingCreate.from_dict(booking_create_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


