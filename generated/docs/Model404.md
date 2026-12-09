# Model404


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**request_id** | **str** | ID of the request | 
**error** | [**Model404Error**](Model404Error.md) |  | 

## Example

```python
from nylas_python_sdk.models.model404 import Model404

# TODO update the JSON string below
json = "{}"
# create an instance of Model404 from a JSON string
model404_instance = Model404.from_json(json)
# print the JSON string representation of the object
print(Model404.to_json())

# convert the object into a dict
model404_dict = model404_instance.to_dict()
# create an instance of Model404 from a dict
model404_from_dict = Model404.from_dict(model404_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


