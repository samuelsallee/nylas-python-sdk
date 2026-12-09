# InlineObject37


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**request_id** | **str** | The request ID. | [optional] 
**data** | [**SmartComposeSuggestion**](SmartComposeSuggestion.md) |  | [optional] 

## Example

```python
from nylas_python_sdk.models.inline_object37 import InlineObject37

# TODO update the JSON string below
json = "{}"
# create an instance of InlineObject37 from a JSON string
inline_object37_instance = InlineObject37.from_json(json)
# print the JSON string representation of the object
print(InlineObject37.to_json())

# convert the object into a dict
inline_object37_dict = inline_object37_instance.to_dict()
# create an instance of InlineObject37 from a dict
inline_object37_from_dict = InlineObject37.from_dict(inline_object37_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


