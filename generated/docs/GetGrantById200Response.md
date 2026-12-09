# GetGrantById200Response


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**request_id** | **str** | ID of the request | [optional] 
**data** | [**GrantObject**](GrantObject.md) |  | [optional] 

## Example

```python
from nylas_python_sdk.models.get_grant_by_id200_response import GetGrantById200Response

# TODO update the JSON string below
json = "{}"
# create an instance of GetGrantById200Response from a JSON string
get_grant_by_id200_response_instance = GetGrantById200Response.from_json(json)
# print the JSON string representation of the object
print(GetGrantById200Response.to_json())

# convert the object into a dict
get_grant_by_id200_response_dict = get_grant_by_id200_response_instance.to_dict()
# create an instance of GetGrantById200Response from a dict
get_grant_by_id200_response_from_dict = GetGrantById200Response.from_dict(get_grant_by_id200_response_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


