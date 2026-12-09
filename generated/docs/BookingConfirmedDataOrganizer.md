# BookingConfirmedDataOrganizer

The participant designated as the organizer of the event.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**email** | **str** | The organizer&#39;s email address. | [optional] 
**name** | **str** | The organizer&#39;s name. | [optional] 

## Example

```python
from nylas_python_sdk.models.booking_confirmed_data_organizer import BookingConfirmedDataOrganizer

# TODO update the JSON string below
json = "{}"
# create an instance of BookingConfirmedDataOrganizer from a JSON string
booking_confirmed_data_organizer_instance = BookingConfirmedDataOrganizer.from_json(json)
# print the JSON string representation of the object
print(BookingConfirmedDataOrganizer.to_json())

# convert the object into a dict
booking_confirmed_data_organizer_dict = booking_confirmed_data_organizer_instance.to_dict()
# create an instance of BookingConfirmedDataOrganizer from a dict
booking_confirmed_data_organizer_from_dict = BookingConfirmedDataOrganizer.from_dict(booking_confirmed_data_organizer_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


