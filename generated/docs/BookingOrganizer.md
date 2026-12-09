# BookingOrganizer

The participant that is designated as the organizer of the event.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**email** | **str** | The organizer&#39;s email address. | [optional] 
**name** | **str** | The organizer&#39;s name. | [optional] 

## Example

```python
from nylas_python_sdk.models.booking_organizer import BookingOrganizer

# TODO update the JSON string below
json = "{}"
# create an instance of BookingOrganizer from a JSON string
booking_organizer_instance = BookingOrganizer.from_json(json)
# print the JSON string representation of the object
print(BookingOrganizer.to_json())

# convert the object into a dict
booking_organizer_dict = booking_organizer_instance.to_dict()
# create an instance of BookingOrganizer from a dict
booking_organizer_from_dict = BookingOrganizer.from_dict(booking_organizer_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


