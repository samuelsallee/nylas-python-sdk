# Error7Error

Response error object.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**code** | **str** | The error code. It has the same value as &#x60;type&#x60;. | [optional] 
**type** | **str** | The error type. | [optional] 
**message** | **str** | The error message. | [optional] 

## Example

```python
from nylas_python_sdk.models.error7_error import Error7Error

# TODO update the JSON string below
json = "{}"
# create an instance of Error7Error from a JSON string
error7_error_instance = Error7Error.from_json(json)
# print the JSON string representation of the object
print(Error7Error.to_json())

# convert the object into a dict
error7_error_dict = error7_error_instance.to_dict()
# create an instance of Error7Error from a dict
error7_error_from_dict = Error7Error.from_dict(error7_error_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


