# Error3Error

Response error object.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**type** | **str** | The error type. | [optional] 
**message** | **str** | The error message. | [optional] 

## Example

```python
from nylas_python_sdk.models.error3_error import Error3Error

# TODO update the JSON string below
json = "{}"
# create an instance of Error3Error from a JSON string
error3_error_instance = Error3Error.from_json(json)
# print the JSON string representation of the object
print(Error3Error.to_json())

# convert the object into a dict
error3_error_dict = error3_error_instance.to_dict()
# create an instance of Error3Error from a dict
error3_error_from_dict = Error3Error.from_dict(error3_error_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


