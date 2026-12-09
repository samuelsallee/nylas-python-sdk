# InlineObject86Error


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**type** | **str** | The type of error that occurred. | 
**message** | **str** | A human-readable message describing the error. | 

## Example

```python
from nylas_python_sdk.models.inline_object86_error import InlineObject86Error

# TODO update the JSON string below
json = "{}"
# create an instance of InlineObject86Error from a JSON string
inline_object86_error_instance = InlineObject86Error.from_json(json)
# print the JSON string representation of the object
print(InlineObject86Error.to_json())

# convert the object into a dict
inline_object86_error_dict = inline_object86_error_instance.to_dict()
# create an instance of InlineObject86Error from a dict
inline_object86_error_from_dict = InlineObject86Error.from_dict(inline_object86_error_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


