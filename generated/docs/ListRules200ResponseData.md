# ListRules200ResponseData


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**items** | [**List[RuleObject]**](RuleObject.md) | The rules on this page of results. | [optional] 
**next_cursor** | **str** | A token to use for paginating through results. Present when there are more results. Pass this value as &#x60;page_token&#x60; in the next request. | [optional] 

## Example

```python
from nylas_python_sdk.models.list_rules200_response_data import ListRules200ResponseData

# TODO update the JSON string below
json = "{}"
# create an instance of ListRules200ResponseData from a JSON string
list_rules200_response_data_instance = ListRules200ResponseData.from_json(json)
# print the JSON string representation of the object
print(ListRules200ResponseData.to_json())

# convert the object into a dict
list_rules200_response_data_dict = list_rules200_response_data_instance.to_dict()
# create an instance of ListRules200ResponseData from a dict
list_rules200_response_data_from_dict = ListRules200ResponseData.from_dict(list_rules200_response_data_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


