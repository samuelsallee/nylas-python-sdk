# Error4


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**request_id** | **str** | ID of the request. | [optional] 
**error** | [**Error4Error**](Error4Error.md) |  | [optional] 

## Example

```python
from nylas_python_sdk.models.error4 import Error4

# TODO update the JSON string below
json = "{}"
# create an instance of Error4 from a JSON string
error4_instance = Error4.from_json(json)
# print the JSON string representation of the object
print(Error4.to_json())

# convert the object into a dict
error4_dict = error4_instance.to_dict()
# create an instance of Error4 from a dict
error4_from_dict = Error4.from_dict(error4_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


