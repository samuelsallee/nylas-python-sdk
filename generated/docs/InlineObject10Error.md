# InlineObject10Error


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**code** | **str** | The error code. | [optional] 
**type** | **str** | The error type. | [optional] 
**message** | **str** | A human-readable message with details about the error. | [optional] 

## Example

```python
from nylas_python_sdk.models.inline_object10_error import InlineObject10Error

# TODO update the JSON string below
json = "{}"
# create an instance of InlineObject10Error from a JSON string
inline_object10_error_instance = InlineObject10Error.from_json(json)
# print the JSON string representation of the object
print(InlineObject10Error.to_json())

# convert the object into a dict
inline_object10_error_dict = inline_object10_error_instance.to_dict()
# create an instance of InlineObject10Error from a dict
inline_object10_error_from_dict = InlineObject10Error.from_dict(inline_object10_error_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


