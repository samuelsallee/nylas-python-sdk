# TimeSlot


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**emails** | **List[str]** | A list of participant email addresses for this time slot. This field may be &#x60;null&#x60;. Treat &#x60;null&#x60; the same as an empty array. | [optional] 
**start_time** | **int** | The start of a time slot, in seconds using the Unix timestamp format. | [optional] 
**end_time** | **int** | The end of a time slot, in seconds using the Unix timestamp format. | [optional] 

## Example

```python
from nylas_python_sdk.models.time_slot import TimeSlot

# TODO update the JSON string below
json = "{}"
# create an instance of TimeSlot from a JSON string
time_slot_instance = TimeSlot.from_json(json)
# print the JSON string representation of the object
print(TimeSlot.to_json())

# convert the object into a dict
time_slot_dict = time_slot_instance.to_dict()
# create an instance of TimeSlot from a dict
time_slot_from_dict = TimeSlot.from_dict(time_slot_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


