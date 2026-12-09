# BookingConfirm


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**salt** | **str** | The salt extracted from the booking reference embedded in the organizer confirmation link, encoded as a URL-safe base64 string (without padding). | 
**status** | **str** | The action to take on the pending booking. | 
**cancellation_reason** | **str** | The reason that the booking is being cancelled. | [optional] 

## Example

```python
from nylas_python_sdk.models.booking_confirm import BookingConfirm

# TODO update the JSON string below
json = "{}"
# create an instance of BookingConfirm from a JSON string
booking_confirm_instance = BookingConfirm.from_json(json)
# print the JSON string representation of the object
print(BookingConfirm.to_json())

# convert the object into a dict
booking_confirm_dict = booking_confirm_instance.to_dict()
# create an instance of BookingConfirm from a dict
booking_confirm_from_dict = BookingConfirm.from_dict(booking_confirm_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


