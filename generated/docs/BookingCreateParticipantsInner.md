# BookingCreateParticipantsInner


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**email** | **str** | The participant&#39;s email address. | [optional] 

## Example

```python
from nylas_python_sdk.models.booking_create_participants_inner import BookingCreateParticipantsInner

# TODO update the JSON string below
json = "{}"
# create an instance of BookingCreateParticipantsInner from a JSON string
booking_create_participants_inner_instance = BookingCreateParticipantsInner.from_json(json)
# print the JSON string representation of the object
print(BookingCreateParticipantsInner.to_json())

# convert the object into a dict
booking_create_participants_inner_dict = booking_create_participants_inner_instance.to_dict()
# create an instance of BookingCreateParticipantsInner from a dict
booking_create_participants_inner_from_dict = BookingCreateParticipantsInner.from_dict(booking_create_participants_inner_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


