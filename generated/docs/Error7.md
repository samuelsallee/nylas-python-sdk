# Error7


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**request_id** | **str** | ID of the request. | [optional] 
**error** | [**Error7Error**](Error7Error.md) |  | [optional] 

## Example

```python
from nylas_python_sdk.models.error7 import Error7

# TODO update the JSON string below
json = "{}"
# create an instance of Error7 from a JSON string
error7_instance = Error7.from_json(json)
# print the JSON string representation of the object
print(Error7.to_json())

# convert the object into a dict
error7_dict = error7_instance.to_dict()
# create an instance of Error7 from a dict
error7_from_dict = Error7.from_dict(error7_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


