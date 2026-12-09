# Error10


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**request_id** | **str** | The request ID. | [optional] 
**error** | [**Error10Error**](Error10Error.md) |  | [optional] 

## Example

```python
from nylas_python_sdk.models.error10 import Error10

# TODO update the JSON string below
json = "{}"
# create an instance of Error10 from a JSON string
error10_instance = Error10.from_json(json)
# print the JSON string representation of the object
print(Error10.to_json())

# convert the object into a dict
error10_dict = error10_instance.to_dict()
# create an instance of Error10 from a dict
error10_from_dict = Error10.from_dict(error10_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


