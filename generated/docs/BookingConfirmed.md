# BookingConfirmed

Returned when the booking was confirmed.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**request_id** | **str** | The ID of the request. | 
**data** | [**BookingConfirmedData**](BookingConfirmedData.md) |  | 

## Example

```python
from nylas_python_sdk.models.booking_confirmed import BookingConfirmed

# TODO update the JSON string below
json = "{}"
# create an instance of BookingConfirmed from a JSON string
booking_confirmed_instance = BookingConfirmed.from_json(json)
# print the JSON string representation of the object
print(BookingConfirmed.to_json())

# convert the object into a dict
booking_confirmed_dict = booking_confirmed_instance.to_dict()
# create an instance of BookingConfirmed from a dict
booking_confirmed_from_dict = BookingConfirmed.from_dict(booking_confirmed_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


