# Error14Error

The response error object.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**code** | **str** | The error code. | [optional] 
**type** | **str** | The error type. | [optional] 
**message** | **str** | The error message. | [optional] 

## Example

```python
from nylas_python_sdk.models.error14_error import Error14Error

# TODO update the JSON string below
json = "{}"
# create an instance of Error14Error from a JSON string
error14_error_instance = Error14Error.from_json(json)
# print the JSON string representation of the object
print(Error14Error.to_json())

# convert the object into a dict
error14_error_dict = error14_error_instance.to_dict()
# create an instance of Error14Error from a dict
error14_error_from_dict = Error14Error.from_dict(error14_error_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


