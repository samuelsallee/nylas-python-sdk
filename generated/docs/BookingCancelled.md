# BookingCancelled

Returned when the booking was cancelled. The response contains only `request_id`.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**request_id** | **str** | The ID of the request. | 

## Example

```python
from nylas_python_sdk.models.booking_cancelled import BookingCancelled

# TODO update the JSON string below
json = "{}"
# create an instance of BookingCancelled from a JSON string
booking_cancelled_instance = BookingCancelled.from_json(json)
# print the JSON string representation of the object
print(BookingCancelled.to_json())

# convert the object into a dict
booking_cancelled_dict = booking_cancelled_instance.to_dict()
# create an instance of BookingCancelled from a dict
booking_cancelled_from_dict = BookingCancelled.from_dict(booking_cancelled_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


