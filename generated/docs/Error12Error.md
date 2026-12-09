# Error12Error

Response error object.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**type** | **str** | Error Type | [optional] 
**message** | **str** | Error Message | [optional] 

## Example

```python
from nylas_python_sdk.models.error12_error import Error12Error

# TODO update the JSON string below
json = "{}"
# create an instance of Error12Error from a JSON string
error12_error_instance = Error12Error.from_json(json)
# print the JSON string representation of the object
print(Error12Error.to_json())

# convert the object into a dict
error12_error_dict = error12_error_instance.to_dict()
# create an instance of Error12Error from a dict
error12_error_from_dict = Error12Error.from_dict(error12_error_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


