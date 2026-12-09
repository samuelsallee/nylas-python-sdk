# DeleteBookingsIdRequest


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**cancellation_reason** | **str** | The reason that the booking is being cancelled. | [optional] 

## Example

```python
from nylas_python_sdk.models.delete_bookings_id_request import DeleteBookingsIdRequest

# TODO update the JSON string below
json = "{}"
# create an instance of DeleteBookingsIdRequest from a JSON string
delete_bookings_id_request_instance = DeleteBookingsIdRequest.from_json(json)
# print the JSON string representation of the object
print(DeleteBookingsIdRequest.to_json())

# convert the object into a dict
delete_bookings_id_request_dict = delete_bookings_id_request_instance.to_dict()
# create an instance of DeleteBookingsIdRequest from a dict
delete_bookings_id_request_from_dict = DeleteBookingsIdRequest.from_dict(delete_bookings_id_request_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


