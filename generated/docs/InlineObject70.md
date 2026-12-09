# InlineObject70


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**request_id** | **str** | The request ID. | [optional] 
**data** | [**StandaloneNotetaker**](StandaloneNotetaker.md) |  | [optional] 

## Example

```python
from nylas_python_sdk.models.inline_object70 import InlineObject70

# TODO update the JSON string below
json = "{}"
# create an instance of InlineObject70 from a JSON string
inline_object70_instance = InlineObject70.from_json(json)
# print the JSON string representation of the object
print(InlineObject70.to_json())

# convert the object into a dict
inline_object70_dict = inline_object70_instance.to_dict()
# create an instance of InlineObject70 from a dict
inline_object70_from_dict = InlineObject70.from_dict(inline_object70_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


