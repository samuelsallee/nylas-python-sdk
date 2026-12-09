# ListListItems200Response


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**request_id** | **str** | ID of the request. | [optional] 
**data** | [**List[ListItemObject]**](ListItemObject.md) |  | [optional] 
**next_cursor** | **str** | A token to use for paginating through results. If present, pass this value as &#x60;page_token&#x60; in the next request. | [optional] 

## Example

```python
from nylas_python_sdk.models.list_list_items200_response import ListListItems200Response

# TODO update the JSON string below
json = "{}"
# create an instance of ListListItems200Response from a JSON string
list_list_items200_response_instance = ListListItems200Response.from_json(json)
# print the JSON string representation of the object
print(ListListItems200Response.to_json())

# convert the object into a dict
list_list_items200_response_dict = list_list_items200_response_instance.to_dict()
# create an instance of ListListItems200Response from a dict
list_list_items200_response_from_dict = ListListItems200Response.from_dict(list_list_items200_response_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


