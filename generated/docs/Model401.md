# Model401


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**request_id** | **str** | ID of the request | [optional] 
**success** | **bool** | Nylas returns &#x60;false&#x60; when the request has no valid credential. | [optional] 
**error** | [**Model401Error**](Model401Error.md) |  | 

## Example

```python
from nylas_python_sdk.models.model401 import Model401

# TODO update the JSON string below
json = "{}"
# create an instance of Model401 from a JSON string
model401_instance = Model401.from_json(json)
# print the JSON string representation of the object
print(Model401.to_json())

# convert the object into a dict
model401_dict = model401_instance.to_dict()
# create an instance of Model401 from a dict
model401_from_dict = Model401.from_dict(model401_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


