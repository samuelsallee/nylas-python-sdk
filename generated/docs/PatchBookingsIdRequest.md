# PatchBookingsIdRequest


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**start_time** | **int** | The event&#39;s start time, in seconds using the Unix timestamp format. | 
**end_time** | **int** | The event&#39;s end time, in seconds using the Unix timestamp format.\\ | 
**guest** | [**BookingUpdateGuest**](BookingUpdateGuest.md) |  | [optional] 
**timezone** | **str** | The guest&#39;s timezone, used in email notifications. If not provided, Nylas keeps the timezone from the existing booking. | [optional] 
**email_language** | **str** | The language of the guest email notifications. If not provided, Nylas keeps the language from the existing booking. | [optional] 
**additional_guests** | [**List[BookingCreateAdditionalGuestsInner]**](BookingCreateAdditionalGuestsInner.md) | A list of additional guests to include in the booking. If provided, this list replaces the additional guests on the existing booking. | [optional] 
**additional_fields** | **Dict[str, str]** | A dictionary of additional field keys mapped to the values populated by the guest in the booking form. If provided, it replaces the additional fields on the existing booking. | [optional] 
**calendar_id** | **str** | The ID of the calendar to access. | 
**event_id** | **str** | The ID of the event to update. | 
**master_id** | **str** | (Recurring group events only, required) The ID of the recurring series that the occurrence in &#x60;event_id&#x60; belongs to. Use the &#x60;master_id&#x60; from the same time slot as &#x60;event_id&#x60;. | [optional] 

## Example

```python
from nylas_python_sdk.models.patch_bookings_id_request import PatchBookingsIdRequest

# TODO update the JSON string below
json = "{}"
# create an instance of PatchBookingsIdRequest from a JSON string
patch_bookings_id_request_instance = PatchBookingsIdRequest.from_json(json)
# print the JSON string representation of the object
print(PatchBookingsIdRequest.to_json())

# convert the object into a dict
patch_bookings_id_request_dict = patch_bookings_id_request_instance.to_dict()
# create an instance of PatchBookingsIdRequest from a dict
patch_bookings_id_request_from_dict = PatchBookingsIdRequest.from_dict(patch_bookings_id_request_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


