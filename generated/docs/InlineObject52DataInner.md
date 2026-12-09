# InlineObject52DataInner


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**email** | **str** | The participant&#39;s email address. | [optional] 
**time_slots** | [**List[InlineObject52DataInnerTimeSlotsInner]**](InlineObject52DataInnerTimeSlotsInner.md) | An array of busy time slots. This field may be &#x60;null&#x60; when a free/busy lookup returns an error for a specific email address. | [optional] 
**error** | **str** | If Nylas encounters an error fetching data for a participant, this field contains a description of the error. | [optional] 
**object** | **str** | The object type. If the request succeeds, the value is &#x60;free_busy&#x60;. If the request fails, the value is &#x60;error&#x60;. | [optional] 

## Example

```python
from nylas_python_sdk.models.inline_object52_data_inner import InlineObject52DataInner

# TODO update the JSON string below
json = "{}"
# create an instance of InlineObject52DataInner from a JSON string
inline_object52_data_inner_instance = InlineObject52DataInner.from_json(json)
# print the JSON string representation of the object
print(InlineObject52DataInner.to_json())

# convert the object into a dict
inline_object52_data_inner_dict = inline_object52_data_inner_instance.to_dict()
# create an instance of InlineObject52DataInner from a dict
inline_object52_data_inner_from_dict = InlineObject52DataInner.from_dict(inline_object52_data_inner_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


