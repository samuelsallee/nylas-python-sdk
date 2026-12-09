# Error6Error

The response error object.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**type** | **str** | The error type. | [optional] 
**message** | **str** | The error message. | [optional] 
**provider_error** | **str** | The provider&#39;s own error, when the provider returned one. | [optional] 

## Example

```python
from nylas_python_sdk.models.error6_error import Error6Error

# TODO update the JSON string below
json = "{}"
# create an instance of Error6Error from a JSON string
error6_error_instance = Error6Error.from_json(json)
# print the JSON string representation of the object
print(Error6Error.to_json())

# convert the object into a dict
error6_error_dict = error6_error_instance.to_dict()
# create an instance of Error6Error from a dict
error6_error_from_dict = Error6Error.from_dict(error6_error_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


