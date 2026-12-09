# Error6


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**request_id** | **str** | The request ID. | [optional] 
**error** | [**Error6Error**](Error6Error.md) |  | [optional] 

## Example

```python
from nylas_python_sdk.models.error6 import Error6

# TODO update the JSON string below
json = "{}"
# create an instance of Error6 from a JSON string
error6_instance = Error6.from_json(json)
# print the JSON string representation of the object
print(Error6.to_json())

# convert the object into a dict
error6_dict = error6_instance.to_dict()
# create an instance of Error6 from a dict
error6_from_dict = Error6.from_dict(error6_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


