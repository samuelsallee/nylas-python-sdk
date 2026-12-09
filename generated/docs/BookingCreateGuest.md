# BookingCreateGuest

Details about the guest that is creating the booking. The guest `name` and `email` are required.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**email** | **str** | The guest&#39;s email address. | [optional] 
**name** | **str** | The guest&#39;s name. | [optional] 

## Example

```python
from nylas_python_sdk.models.booking_create_guest import BookingCreateGuest

# TODO update the JSON string below
json = "{}"
# create an instance of BookingCreateGuest from a JSON string
booking_create_guest_instance = BookingCreateGuest.from_json(json)
# print the JSON string representation of the object
print(BookingCreateGuest.to_json())

# convert the object into a dict
booking_create_guest_dict = booking_create_guest_instance.to_dict()
# create an instance of BookingCreateGuest from a dict
booking_create_guest_from_dict = BookingCreateGuest.from_dict(booking_create_guest_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


