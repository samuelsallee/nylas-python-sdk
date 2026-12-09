# InlineObject84Error


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**type** | **str** | The type of error that occurred. | 
**message** | **str** | A human-readable message describing the error. | 

## Example

```python
from nylas_python_sdk.models.inline_object84_error import InlineObject84Error

# TODO update the JSON string below
json = "{}"
# create an instance of InlineObject84Error from a JSON string
inline_object84_error_instance = InlineObject84Error.from_json(json)
# print the JSON string representation of the object
print(InlineObject84Error.to_json())

# convert the object into a dict
inline_object84_error_dict = inline_object84_error_instance.to_dict()
# create an instance of InlineObject84Error from a dict
inline_object84_error_from_dict = InlineObject84Error.from_dict(inline_object84_error_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


