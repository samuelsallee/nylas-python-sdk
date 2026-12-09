# InlineObject47


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**request_id** | **str** | The request ID. | [optional] 
**data** | [**Folder**](Folder.md) |  | [optional] 

## Example

```python
from nylas_python_sdk.models.inline_object47 import InlineObject47

# TODO update the JSON string below
json = "{}"
# create an instance of InlineObject47 from a JSON string
inline_object47_instance = InlineObject47.from_json(json)
# print the JSON string representation of the object
print(InlineObject47.to_json())

# convert the object into a dict
inline_object47_dict = inline_object47_instance.to_dict()
# create an instance of InlineObject47 from a dict
inline_object47_from_dict = InlineObject47.from_dict(inline_object47_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


