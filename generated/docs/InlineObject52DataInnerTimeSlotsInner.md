# InlineObject52DataInnerTimeSlotsInner


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**start_time** | **int** | The beginning of a time slot, in seconds using the Unix timestamp format. | [optional] 
**end_time** | **int** | The end of a time slot, in seconds using the Unix timestamp format. | [optional] 
**status** | **str** | The status of the time slot. | [optional] 
**object** | **str** | The object type (in this case, always &#x60;time_slot&#x60;). | [optional] 

## Example

```python
from nylas_python_sdk.models.inline_object52_data_inner_time_slots_inner import InlineObject52DataInnerTimeSlotsInner

# TODO update the JSON string below
json = "{}"
# create an instance of InlineObject52DataInnerTimeSlotsInner from a JSON string
inline_object52_data_inner_time_slots_inner_instance = InlineObject52DataInnerTimeSlotsInner.from_json(json)
# print the JSON string representation of the object
print(InlineObject52DataInnerTimeSlotsInner.to_json())

# convert the object into a dict
inline_object52_data_inner_time_slots_inner_dict = inline_object52_data_inner_time_slots_inner_instance.to_dict()
# create an instance of InlineObject52DataInnerTimeSlotsInner from a dict
inline_object52_data_inner_time_slots_inner_from_dict = InlineObject52DataInnerTimeSlotsInner.from_dict(inline_object52_data_inner_time_slots_inner_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


