# Error11Error

Response error object.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**code** | **str** | The error code. Some errors don&#39;t include a code. | [optional] 
**type** | **str** | Error Type | [optional] 
**message** | **str** | Error Message | [optional] 
**provider_error** | **str** | Provider Error | [optional] 

## Example

```python
from nylas_python_sdk.models.error11_error import Error11Error

# TODO update the JSON string below
json = "{}"
# create an instance of Error11Error from a JSON string
error11_error_instance = Error11Error.from_json(json)
# print the JSON string representation of the object
print(Error11Error.to_json())

# convert the object into a dict
error11_error_dict = error11_error_instance.to_dict()
# create an instance of Error11Error from a dict
error11_error_from_dict = Error11Error.from_dict(error11_error_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


