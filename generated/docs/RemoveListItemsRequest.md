# RemoveListItemsRequest


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**items** | **List[str]** |  | 

## Example

```python
from nylas_python_sdk.models.remove_list_items_request import RemoveListItemsRequest

# TODO update the JSON string below
json = "{}"
# create an instance of RemoveListItemsRequest from a JSON string
remove_list_items_request_instance = RemoveListItemsRequest.from_json(json)
# print the JSON string representation of the object
print(RemoveListItemsRequest.to_json())

# convert the object into a dict
remove_list_items_request_dict = remove_list_items_request_instance.to_dict()
# create an instance of RemoveListItemsRequest from a dict
remove_list_items_request_from_dict = RemoveListItemsRequest.from_dict(remove_list_items_request_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


