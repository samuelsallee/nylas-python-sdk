# GetApplication200Response


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**request_id** | **str** | ID of the request | [optional] 
**data** | [**ApplicationObject**](ApplicationObject.md) |  | [optional] 

## Example

```python
from nylas_python_sdk.models.get_application200_response import GetApplication200Response

# TODO update the JSON string below
json = "{}"
# create an instance of GetApplication200Response from a JSON string
get_application200_response_instance = GetApplication200Response.from_json(json)
# print the JSON string representation of the object
print(GetApplication200Response.to_json())

# convert the object into a dict
get_application200_response_dict = get_application200_response_instance.to_dict()
# create an instance of GetApplication200Response from a dict
get_application200_response_from_dict = GetApplication200Response.from_dict(get_application200_response_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


