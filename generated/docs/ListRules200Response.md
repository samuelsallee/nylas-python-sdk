# ListRules200Response


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**request_id** | **str** | ID of the request. | [optional] 
**data** | [**ListRules200ResponseData**](ListRules200ResponseData.md) |  | [optional] 

## Example

```python
from nylas_python_sdk.models.list_rules200_response import ListRules200Response

# TODO update the JSON string below
json = "{}"
# create an instance of ListRules200Response from a JSON string
list_rules200_response_instance = ListRules200Response.from_json(json)
# print the JSON string representation of the object
print(ListRules200Response.to_json())

# convert the object into a dict
list_rules200_response_dict = list_rules200_response_instance.to_dict()
# create an instance of ListRules200Response from a dict
list_rules200_response_from_dict = ListRules200Response.from_dict(list_rules200_response_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


