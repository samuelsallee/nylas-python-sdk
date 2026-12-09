# Model400


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**request_id** | **str** | ID of the request | 
**error** | [**Model400Error**](Model400Error.md) |  | 

## Example

```python
from nylas_python_sdk.models.model400 import Model400

# TODO update the JSON string below
json = "{}"
# create an instance of Model400 from a JSON string
model400_instance = Model400.from_json(json)
# print the JSON string representation of the object
print(Model400.to_json())

# convert the object into a dict
model400_dict = model400_instance.to_dict()
# create an instance of Model400 from a dict
model400_from_dict = Model400.from_dict(model400_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


