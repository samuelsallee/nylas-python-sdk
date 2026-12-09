# Model401Error

Error object

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**code** | **str** | Error code. Some errors don&#39;t include a code. | [optional] 
**type** | **str** | Type of error | [optional] 
**message** | **str** | Informative error message | [optional] 
**provider_error** | **str** | (OPTIONAL) informative error message from provider&#39;s side | [optional] 

## Example

```python
from nylas_python_sdk.models.model401_error import Model401Error

# TODO update the JSON string below
json = "{}"
# create an instance of Model401Error from a JSON string
model401_error_instance = Model401Error.from_json(json)
# print the JSON string representation of the object
print(Model401Error.to_json())

# convert the object into a dict
model401_error_dict = model401_error_instance.to_dict()
# create an instance of Model401Error from a dict
model401_error_from_dict = Model401Error.from_dict(model401_error_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


