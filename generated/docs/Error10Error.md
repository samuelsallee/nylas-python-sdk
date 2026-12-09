# Error10Error

The response error object.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**code** | **str** | The error code. Some errors don&#39;t include a code. | [optional] 
**type** | **str** | The error type. | [optional] 
**message** | **str** | The error message. | [optional] 
**provider_error** | **Dict[str, object]** | The raw error body from the provider, if available. Its structure varies by provider. | [optional] 

## Example

```python
from nylas_python_sdk.models.error10_error import Error10Error

# TODO update the JSON string below
json = "{}"
# create an instance of Error10Error from a JSON string
error10_error_instance = Error10Error.from_json(json)
# print the JSON string representation of the object
print(Error10Error.to_json())

# convert the object into a dict
error10_error_dict = error10_error_instance.to_dict()
# create an instance of Error10Error from a dict
error10_error_from_dict = Error10Error.from_dict(error10_error_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


