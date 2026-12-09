# BookingCreateAdditionalGuestsInner


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**email** | **str** | The additional guest&#39;s email address. | [optional] 
**name** | **str** | The additional guest&#39;s name. | [optional] 

## Example

```python
from nylas_python_sdk.models.booking_create_additional_guests_inner import BookingCreateAdditionalGuestsInner

# TODO update the JSON string below
json = "{}"
# create an instance of BookingCreateAdditionalGuestsInner from a JSON string
booking_create_additional_guests_inner_instance = BookingCreateAdditionalGuestsInner.from_json(json)
# print the JSON string representation of the object
print(BookingCreateAdditionalGuestsInner.to_json())

# convert the object into a dict
booking_create_additional_guests_inner_dict = booking_create_additional_guests_inner_instance.to_dict()
# create an instance of BookingCreateAdditionalGuestsInner from a dict
booking_create_additional_guests_inner_from_dict = BookingCreateAdditionalGuestsInner.from_dict(booking_create_additional_guests_inner_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


