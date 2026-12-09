# BookingUpdate


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**start_time** | **int** | The event&#39;s start time, in seconds using the Unix timestamp format. | 
**end_time** | **int** | The event&#39;s end time, in seconds using the Unix timestamp format. | 
**guest** | [**BookingUpdateGuest**](BookingUpdateGuest.md) |  | [optional] 
**timezone** | **str** | The guest&#39;s timezone, used in email notifications. If not provided, Nylas keeps the timezone from the existing booking. | [optional] 
**email_language** | **str** | The language of the guest email notifications. If not provided, Nylas keeps the language from the existing booking. | [optional] 
**additional_guests** | [**List[BookingCreateAdditionalGuestsInner]**](BookingCreateAdditionalGuestsInner.md) | A list of additional guests to include in the booking. If provided, this list replaces the additional guests on the existing booking. | [optional] 
**additional_fields** | **Dict[str, str]** | A dictionary of additional field keys mapped to the values populated by the guest in the booking form. If provided, it replaces the additional fields on the existing booking. | [optional] 

## Example

```python
from nylas_python_sdk.models.booking_update import BookingUpdate

# TODO update the JSON string below
json = "{}"
# create an instance of BookingUpdate from a JSON string
booking_update_instance = BookingUpdate.from_json(json)
# print the JSON string representation of the object
print(BookingUpdate.to_json())

# convert the object into a dict
booking_update_dict = booking_update_instance.to_dict()
# create an instance of BookingUpdate from a dict
booking_update_from_dict = BookingUpdate.from_dict(booking_update_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


