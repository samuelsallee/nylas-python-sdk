# Error14


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**request_id** | **str** | The request ID. | [optional] 
**error** | [**Error14Error**](Error14Error.md) |  | [optional] 

## Example

```python
from nylas_python_sdk.models.error14 import Error14

# TODO update the JSON string below
json = "{}"
# create an instance of Error14 from a JSON string
error14_instance = Error14.from_json(json)
# print the JSON string representation of the object
print(Error14.to_json())

# convert the object into a dict
error14_dict = error14_instance.to_dict()
# create an instance of Error14 from a dict
error14_from_dict = Error14.from_dict(error14_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


