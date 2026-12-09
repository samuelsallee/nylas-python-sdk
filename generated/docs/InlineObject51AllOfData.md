# InlineObject51AllOfData

The response to a successful request to get availability for a participant.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**order** | **List[str]** | (Round-robin events only) The order of participants in line to attend the proposed meeting. | [optional] 
**time_slots** | [**List[TimeSlot]**](TimeSlot.md) | An array of the available time slots when you can create a meeting using the requested settings. This field may be &#x60;null&#x60; if no time slots are available. Treat &#x60;null&#x60; the same as an empty array. | [optional] 

## Example

```python
from nylas_python_sdk.models.inline_object51_all_of_data import InlineObject51AllOfData

# TODO update the JSON string below
json = "{}"
# create an instance of InlineObject51AllOfData from a JSON string
inline_object51_all_of_data_instance = InlineObject51AllOfData.from_json(json)
# print the JSON string representation of the object
print(InlineObject51AllOfData.to_json())

# convert the object into a dict
inline_object51_all_of_data_dict = inline_object51_all_of_data_instance.to_dict()
# create an instance of InlineObject51AllOfData from a dict
inline_object51_all_of_data_from_dict = InlineObject51AllOfData.from_dict(inline_object51_all_of_data_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


