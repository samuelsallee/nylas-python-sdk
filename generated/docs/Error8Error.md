# Error8Error

The response error object.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**code** | **str** | The error code. This is the same value as &#x60;type&#x60;. | [optional] 
**type** | **str** | The error type. | [optional] 
**message** | **str** | The error message. | [optional] 

## Example

```python
from nylas_python_sdk.models.error8_error import Error8Error

# TODO update the JSON string below
json = "{}"
# create an instance of Error8Error from a JSON string
error8_error_instance = Error8Error.from_json(json)
# print the JSON string representation of the object
print(Error8Error.to_json())

# convert the object into a dict
error8_error_dict = error8_error_instance.to_dict()
# create an instance of Error8Error from a dict
error8_error_from_dict = Error8Error.from_dict(error8_error_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


