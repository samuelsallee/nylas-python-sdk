# InlineObject82Error


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**code** | **str** | The error code. Some errors don&#39;t include a code. | [optional] 
**type** | **str** | The type of error that occurred. | 
**message** | **str** | A human-readable message describing the error. | 

## Example

```python
from nylas_python_sdk.models.inline_object82_error import InlineObject82Error

# TODO update the JSON string below
json = "{}"
# create an instance of InlineObject82Error from a JSON string
inline_object82_error_instance = InlineObject82Error.from_json(json)
# print the JSON string representation of the object
print(InlineObject82Error.to_json())

# convert the object into a dict
inline_object82_error_dict = inline_object82_error_instance.to_dict()
# create an instance of InlineObject82Error from a dict
inline_object82_error_from_dict = InlineObject82Error.from_dict(inline_object82_error_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


