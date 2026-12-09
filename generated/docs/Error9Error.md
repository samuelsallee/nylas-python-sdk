# Error9Error

The response error object.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**type** | **str** | The error type. | [optional] 
**message** | **str** | The error message. | [optional] 
**provider_error** | **str** | The error from the provider. | [optional] 

## Example

```python
from nylas_python_sdk.models.error9_error import Error9Error

# TODO update the JSON string below
json = "{}"
# create an instance of Error9Error from a JSON string
error9_error_instance = Error9Error.from_json(json)
# print the JSON string representation of the object
print(Error9Error.to_json())

# convert the object into a dict
error9_error_dict = error9_error_instance.to_dict()
# create an instance of Error9Error from a dict
error9_error_from_dict = Error9Error.from_dict(error9_error_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


