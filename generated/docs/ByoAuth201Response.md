# ByoAuth201Response


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**request_id** | **str** | The request ID. | [optional] 
**data** | [**GrantObject**](GrantObject.md) |  | [optional] 

## Example

```python
from nylas_python_sdk.models.byo_auth201_response import ByoAuth201Response

# TODO update the JSON string below
json = "{}"
# create an instance of ByoAuth201Response from a JSON string
byo_auth201_response_instance = ByoAuth201Response.from_json(json)
# print the JSON string representation of the object
print(ByoAuth201Response.to_json())

# convert the object into a dict
byo_auth201_response_dict = byo_auth201_response_instance.to_dict()
# create an instance of ByoAuth201Response from a dict
byo_auth201_response_from_dict = ByoAuth201Response.from_dict(byo_auth201_response_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


