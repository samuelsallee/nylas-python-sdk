# Error12


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**request_id** | **str** | ID of the request | [optional] 
**error** | [**Error12Error**](Error12Error.md) |  | [optional] 

## Example

```python
from nylas_python_sdk.models.error12 import Error12

# TODO update the JSON string below
json = "{}"
# create an instance of Error12 from a JSON string
error12_instance = Error12.from_json(json)
# print the JSON string representation of the object
print(Error12.to_json())

# convert the object into a dict
error12_dict = error12_instance.to_dict()
# create an instance of Error12 from a dict
error12_from_dict = Error12.from_dict(error12_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


