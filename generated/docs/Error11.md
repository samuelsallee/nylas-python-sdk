# Error11


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**request_id** | **str** | ID of the request | [optional] 
**error** | [**Error11Error**](Error11Error.md) |  | [optional] 

## Example

```python
from nylas_python_sdk.models.error11 import Error11

# TODO update the JSON string below
json = "{}"
# create an instance of Error11 from a JSON string
error11_instance = Error11.from_json(json)
# print the JSON string representation of the object
print(Error11.to_json())

# convert the object into a dict
error11_dict = error11_instance.to_dict()
# create an instance of Error11 from a dict
error11_from_dict = Error11.from_dict(error11_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


