# ErrorSchemaError

The response error object.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**code** | **str** | The error code. Included in some authentication and permission errors. | [optional] 
**type** | **str** | The error type. | [optional] 
**message** | **str** | The error message. | [optional] 

## Example

```python
from nylas_python_sdk.models.error_schema_error import ErrorSchemaError

# TODO update the JSON string below
json = "{}"
# create an instance of ErrorSchemaError from a JSON string
error_schema_error_instance = ErrorSchemaError.from_json(json)
# print the JSON string representation of the object
print(ErrorSchemaError.to_json())

# convert the object into a dict
error_schema_error_dict = error_schema_error_instance.to_dict()
# create an instance of ErrorSchemaError from a dict
error_schema_error_from_dict = ErrorSchemaError.from_dict(error_schema_error_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


