# BookingUpdateGuest

Details about the guest. If not provided, Nylas keeps the guest from the existing booking.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**email** | **str** | The guest&#39;s email address. | [optional] 
**name** | **str** | The guest&#39;s name. | [optional] 

## Example

```python
from nylas_python_sdk.models.booking_update_guest import BookingUpdateGuest

# TODO update the JSON string below
json = "{}"
# create an instance of BookingUpdateGuest from a JSON string
booking_update_guest_instance = BookingUpdateGuest.from_json(json)
# print the JSON string representation of the object
print(BookingUpdateGuest.to_json())

# convert the object into a dict
booking_update_guest_dict = booking_update_guest_instance.to_dict()
# create an instance of BookingUpdateGuest from a dict
booking_update_guest_from_dict = BookingUpdateGuest.from_dict(booking_update_guest_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


