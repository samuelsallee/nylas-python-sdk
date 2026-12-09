# Error3


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**request_id** | **str** | ID of the request. | [optional] 
**error** | [**Error3Error**](Error3Error.md) |  | [optional] 

## Example

```python
from nylas_python_sdk.models.error3 import Error3

# TODO update the JSON string below
json = "{}"
# create an instance of Error3 from a JSON string
error3_instance = Error3.from_json(json)
# print the JSON string representation of the object
print(Error3.to_json())

# convert the object into a dict
error3_dict = error3_instance.to_dict()
# create an instance of Error3 from a dict
error3_from_dict = Error3.from_dict(error3_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


