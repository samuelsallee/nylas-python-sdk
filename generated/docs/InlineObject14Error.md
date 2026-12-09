# InlineObject14Error


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**type** | **str** | An alphanumeric code that represents the error type. | [optional] 
**message** | **str** | A human readable message with details about the error. | [optional] 

## Example

```python
from nylas_python_sdk.models.inline_object14_error import InlineObject14Error

# TODO update the JSON string below
json = "{}"
# create an instance of InlineObject14Error from a JSON string
inline_object14_error_instance = InlineObject14Error.from_json(json)
# print the JSON string representation of the object
print(InlineObject14Error.to_json())

# convert the object into a dict
inline_object14_error_dict = inline_object14_error_instance.to_dict()
# create an instance of InlineObject14Error from a dict
inline_object14_error_from_dict = InlineObject14Error.from_dict(inline_object14_error_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


