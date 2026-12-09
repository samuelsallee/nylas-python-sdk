# Error5Error

The response error object.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**type** | **str** | The error type. | [optional] 
**message** | **str** | The error message. | [optional] 

## Example

```python
from nylas_python_sdk.models.error5_error import Error5Error

# TODO update the JSON string below
json = "{}"
# create an instance of Error5Error from a JSON string
error5_error_instance = Error5Error.from_json(json)
# print the JSON string representation of the object
print(Error5Error.to_json())

# convert the object into a dict
error5_error_dict = error5_error_instance.to_dict()
# create an instance of Error5Error from a dict
error5_error_from_dict = Error5Error.from_dict(error5_error_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


