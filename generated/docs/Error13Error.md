# Error13Error

Response error object.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**type** | **str** | Error Type | [optional] 
**message** | **str** | Error Message | [optional] 
**details** | [**List[Error13ErrorDetailsInner]**](Error13ErrorDetailsInner.md) |  | [optional] 

## Example

```python
from nylas_python_sdk.models.error13_error import Error13Error

# TODO update the JSON string below
json = "{}"
# create an instance of Error13Error from a JSON string
error13_error_instance = Error13Error.from_json(json)
# print the JSON string representation of the object
print(Error13Error.to_json())

# convert the object into a dict
error13_error_dict = error13_error_instance.to_dict()
# create an instance of Error13Error from a dict
error13_error_from_dict = Error13Error.from_dict(error13_error_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


