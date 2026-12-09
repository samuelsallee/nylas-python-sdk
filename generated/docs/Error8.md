# Error8


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**request_id** | **str** | ID of the request. | [optional] 
**error** | [**Error8Error**](Error8Error.md) |  | [optional] 

## Example

```python
from nylas_python_sdk.models.error8 import Error8

# TODO update the JSON string below
json = "{}"
# create an instance of Error8 from a JSON string
error8_instance = Error8.from_json(json)
# print the JSON string representation of the object
print(Error8.to_json())

# convert the object into a dict
error8_dict = error8_instance.to_dict()
# create an instance of Error8 from a dict
error8_from_dict = Error8.from_dict(error8_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


