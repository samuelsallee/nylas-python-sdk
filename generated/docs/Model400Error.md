# Model400Error

Error object

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**type** | **str** | Type of error | [optional] 
**message** | **str** | Informative error message | [optional] [default to 'Bad request']
**provider_error** | **str** | (OPTIONAL) informative error message from provider&#39;s side | [optional] 

## Example

```python
from nylas_python_sdk.models.model400_error import Model400Error

# TODO update the JSON string below
json = "{}"
# create an instance of Model400Error from a JSON string
model400_error_instance = Model400Error.from_json(json)
# print the JSON string representation of the object
print(Model400Error.to_json())

# convert the object into a dict
model400_error_dict = model400_error_instance.to_dict()
# create an instance of Model400Error from a dict
model400_error_from_dict = Model400Error.from_dict(model400_error_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


