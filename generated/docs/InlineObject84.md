# InlineObject84


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**request_id** | **str** | The ID of the request. | 
**error** | [**InlineObject84Error**](InlineObject84Error.md) |  | 

## Example

```python
from nylas_python_sdk.models.inline_object84 import InlineObject84

# TODO update the JSON string below
json = "{}"
# create an instance of InlineObject84 from a JSON string
inline_object84_instance = InlineObject84.from_json(json)
# print the JSON string representation of the object
print(InlineObject84.to_json())

# convert the object into a dict
inline_object84_dict = inline_object84_instance.to_dict()
# create an instance of InlineObject84 from a dict
inline_object84_from_dict = InlineObject84.from_dict(inline_object84_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


