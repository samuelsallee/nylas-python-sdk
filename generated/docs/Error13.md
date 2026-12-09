# Error13


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**request_id** | **str** | ID of the request | [optional] 
**error** | [**Error13Error**](Error13Error.md) |  | [optional] 

## Example

```python
from nylas_python_sdk.models.error13 import Error13

# TODO update the JSON string below
json = "{}"
# create an instance of Error13 from a JSON string
error13_instance = Error13.from_json(json)
# print the JSON string representation of the object
print(Error13.to_json())

# convert the object into a dict
error13_dict = error13_instance.to_dict()
# create an instance of Error13 from a dict
error13_from_dict = Error13.from_dict(error13_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


