# Model403


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**request_id** | **str** | ID of the request | 
**error** | [**Model403Error**](Model403Error.md) |  | 

## Example

```python
from nylas_python_sdk.models.model403 import Model403

# TODO update the JSON string below
json = "{}"
# create an instance of Model403 from a JSON string
model403_instance = Model403.from_json(json)
# print the JSON string representation of the object
print(Model403.to_json())

# convert the object into a dict
model403_dict = model403_instance.to_dict()
# create an instance of Model403 from a dict
model403_from_dict = Model403.from_dict(model403_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


