# InlineObject67


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**request_id** | **str** | The request ID. | [optional] 
**data** | [**NotetakerMedia**](NotetakerMedia.md) |  | [optional] 

## Example

```python
from nylas_python_sdk.models.inline_object67 import InlineObject67

# TODO update the JSON string below
json = "{}"
# create an instance of InlineObject67 from a JSON string
inline_object67_instance = InlineObject67.from_json(json)
# print the JSON string representation of the object
print(InlineObject67.to_json())

# convert the object into a dict
inline_object67_dict = inline_object67_instance.to_dict()
# create an instance of InlineObject67 from a dict
inline_object67_from_dict = InlineObject67.from_dict(inline_object67_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


