# Error13ErrorDetailsInner


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**loc** | [**List[LocationInner]**](LocationInner.md) |  | [optional] 
**msg** | **str** |  | [optional] 
**type** | **str** |  | [optional] 
**ctx** | **str** | Extra information about the validation error, when available. | [optional] 

## Example

```python
from nylas_python_sdk.models.error13_error_details_inner import Error13ErrorDetailsInner

# TODO update the JSON string below
json = "{}"
# create an instance of Error13ErrorDetailsInner from a JSON string
error13_error_details_inner_instance = Error13ErrorDetailsInner.from_json(json)
# print the JSON string representation of the object
print(Error13ErrorDetailsInner.to_json())

# convert the object into a dict
error13_error_details_inner_dict = error13_error_details_inner_instance.to_dict()
# create an instance of Error13ErrorDetailsInner from a dict
error13_error_details_inner_from_dict = Error13ErrorDetailsInner.from_dict(error13_error_details_inner_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


