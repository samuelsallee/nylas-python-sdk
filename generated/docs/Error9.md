# Error9


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**request_id** | **str** | The request ID. | [optional] 
**error** | [**Error9Error**](Error9Error.md) |  | [optional] 

## Example

```python
from nylas_python_sdk.models.error9 import Error9

# TODO update the JSON string below
json = "{}"
# create an instance of Error9 from a JSON string
error9_instance = Error9.from_json(json)
# print the JSON string representation of the object
print(Error9.to_json())

# convert the object into a dict
error9_dict = error9_instance.to_dict()
# create an instance of Error9 from a dict
error9_from_dict = Error9.from_dict(error9_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


