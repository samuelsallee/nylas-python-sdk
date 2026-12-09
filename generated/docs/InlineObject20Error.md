# InlineObject20Error


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**type** | **str** | An alphanumeric code that represents the error type. | [optional] 
**message** | **str** | A human readable message with details about the error. | [optional] 

## Example

```python
from nylas_python_sdk.models.inline_object20_error import InlineObject20Error

# TODO update the JSON string below
json = "{}"
# create an instance of InlineObject20Error from a JSON string
inline_object20_error_instance = InlineObject20Error.from_json(json)
# print the JSON string representation of the object
print(InlineObject20Error.to_json())

# convert the object into a dict
inline_object20_error_dict = inline_object20_error_instance.to_dict()
# create an instance of InlineObject20Error from a dict
inline_object20_error_from_dict = InlineObject20Error.from_dict(inline_object20_error_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


