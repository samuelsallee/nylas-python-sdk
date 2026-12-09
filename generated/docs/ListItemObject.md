# ListItemObject


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**id** | **str** | Globally unique identifier for the list item (UUID). | [optional] 
**list_id** | **str** | The ID of the list that contains the item. | [optional] 
**value** | **str** | The item&#39;s value, normalized (lowercased and trimmed) on write. The format depends on the parent list&#39;s &#x60;type&#x60;: a domain, a top-level domain, or an email address. | [optional] 
**created_at** | **int** | When the item was added to the list, in seconds using the Unix timestamp format. | [optional] 

## Example

```python
from nylas_python_sdk.models.list_item_object import ListItemObject

# TODO update the JSON string below
json = "{}"
# create an instance of ListItemObject from a JSON string
list_item_object_instance = ListItemObject.from_json(json)
# print the JSON string representation of the object
print(ListItemObject.to_json())

# convert the object into a dict
list_item_object_dict = list_item_object_instance.to_dict()
# create an instance of ListItemObject from a dict
list_item_object_from_dict = ListItemObject.from_dict(list_item_object_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


