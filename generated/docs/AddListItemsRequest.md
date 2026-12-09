# AddListItemsRequest


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**items** | **List[str]** |  | 

## Example

```python
from nylas_python_sdk.models.add_list_items_request import AddListItemsRequest

# TODO update the JSON string below
json = "{}"
# create an instance of AddListItemsRequest from a JSON string
add_list_items_request_instance = AddListItemsRequest.from_json(json)
# print the JSON string representation of the object
print(AddListItemsRequest.to_json())

# convert the object into a dict
add_list_items_request_dict = add_list_items_request_instance.to_dict()
# create an instance of AddListItemsRequest from a dict
add_list_items_request_from_dict = AddListItemsRequest.from_dict(add_list_items_request_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


