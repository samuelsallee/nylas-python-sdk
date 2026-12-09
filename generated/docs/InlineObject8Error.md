# InlineObject8Error


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**type** | **str** | An alphanumeric code that represents the error type. | [optional] 
**message** | **str** | A human readable message with details about the error. | [optional] 

## Example

```python
from nylas_python_sdk.models.inline_object8_error import InlineObject8Error

# TODO update the JSON string below
json = "{}"
# create an instance of InlineObject8Error from a JSON string
inline_object8_error_instance = InlineObject8Error.from_json(json)
# print the JSON string representation of the object
print(InlineObject8Error.to_json())

# convert the object into a dict
inline_object8_error_dict = inline_object8_error_instance.to_dict()
# create an instance of InlineObject8Error from a dict
inline_object8_error_from_dict = InlineObject8Error.from_dict(inline_object8_error_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


