# Error4Error

Response error object.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**code** | **str** | The error code. | [optional] 
**type** | **str** | The error type. | [optional] 
**message** | **str** | The error message. | [optional] 

## Example

```python
from nylas_python_sdk.models.error4_error import Error4Error

# TODO update the JSON string below
json = "{}"
# create an instance of Error4Error from a JSON string
error4_error_instance = Error4Error.from_json(json)
# print the JSON string representation of the object
print(Error4Error.to_json())

# convert the object into a dict
error4_error_dict = error4_error_instance.to_dict()
# create an instance of Error4Error from a dict
error4_error_from_dict = Error4Error.from_dict(error4_error_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


