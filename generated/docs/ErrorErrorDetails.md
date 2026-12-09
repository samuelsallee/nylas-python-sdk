# ErrorErrorDetails

Additional error context. Quota errors include resource_type, limit, and current.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**resource_type** | **str** |  | [optional] 
**limit** | **int** |  | [optional] 
**current** | **int** |  | [optional] 

## Example

```python
from nylas_python_sdk.models.error_error_details import ErrorErrorDetails

# TODO update the JSON string below
json = "{}"
# create an instance of ErrorErrorDetails from a JSON string
error_error_details_instance = ErrorErrorDetails.from_json(json)
# print the JSON string representation of the object
print(ErrorErrorDetails.to_json())

# convert the object into a dict
error_error_details_dict = error_error_details_instance.to_dict()
# create an instance of ErrorErrorDetails from a dict
error_error_details_from_dict = ErrorErrorDetails.from_dict(error_error_details_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


