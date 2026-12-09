# InlineObject86


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**request_id** | **str** | The ID of the request. | 
**error** | [**InlineObject86Error**](InlineObject86Error.md) |  | 

## Example

```python
from nylas_python_sdk.models.inline_object86 import InlineObject86

# TODO update the JSON string below
json = "{}"
# create an instance of InlineObject86 from a JSON string
inline_object86_instance = InlineObject86.from_json(json)
# print the JSON string representation of the object
print(InlineObject86.to_json())

# convert the object into a dict
inline_object86_dict = inline_object86_instance.to_dict()
# create an instance of InlineObject86 from a dict
inline_object86_from_dict = InlineObject86.from_dict(inline_object86_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


