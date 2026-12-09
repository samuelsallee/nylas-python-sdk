# InlineObject89DataInner


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**event** | [**InlineObject89DataInnerEvent**](InlineObject89DataInnerEvent.md) |  | [optional] 
**group_event_info** | [**GroupEventInfo**](GroupEventInfo.md) |  | [optional] 

## Example

```python
from nylas_python_sdk.models.inline_object89_data_inner import InlineObject89DataInner

# TODO update the JSON string below
json = "{}"
# create an instance of InlineObject89DataInner from a JSON string
inline_object89_data_inner_instance = InlineObject89DataInner.from_json(json)
# print the JSON string representation of the object
print(InlineObject89DataInner.to_json())

# convert the object into a dict
inline_object89_data_inner_dict = inline_object89_data_inner_instance.to_dict()
# create an instance of InlineObject89DataInner from a dict
inline_object89_data_inner_from_dict = InlineObject89DataInner.from_dict(inline_object89_data_inner_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


