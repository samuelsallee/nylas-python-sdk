# Error2Error

The response error object.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**code** | **str** | The error code. Some errors don&#39;t include a code. | [optional] 
**type** | **str** | The error type. | [optional] 
**message** | **str** | The error message. | [optional] 
**provider_error** | **str** | The error from the provider. | [optional] 

## Example

```python
from nylas_python_sdk.models.error2_error import Error2Error

# TODO update the JSON string below
json = "{}"
# create an instance of Error2Error from a JSON string
error2_error_instance = Error2Error.from_json(json)
# print the JSON string representation of the object
print(Error2Error.to_json())

# convert the object into a dict
error2_error_dict = error2_error_instance.to_dict()
# create an instance of Error2Error from a dict
error2_error_from_dict = Error2Error.from_dict(error2_error_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


