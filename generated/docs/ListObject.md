# ListObject


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**id** | **str** | Globally unique identifier for the list (UUID). | [optional] 
**name** | **str** | A human-readable name for the list. 1–256 characters. Must be unique within the application. Required on create. | [optional] 
**description** | **str** | An optional description of the list&#39;s purpose. | [optional] 
**type** | **str** | The kind of values the list holds and which rule condition fields it can be used with. Required on create and immutable after creation. &#x60;domain&#x60; holds domain names (matched against &#x60;from.domain&#x60; or &#x60;recipient.domain&#x60;), &#x60;tld&#x60; holds top-level domains (matched against &#x60;from.tld&#x60; or &#x60;recipient.tld&#x60;), and &#x60;address&#x60; holds full email addresses (matched against &#x60;from.address&#x60; or &#x60;recipient.address&#x60;). | [optional] 
**items_count** | **int** | The number of items currently in the list. Read-only; maintained by the system. | [optional] 
**application_id** | **str** | The ID of the application that owns the list. Read-only; derived from the authenticated API key. | [optional] 
**organization_id** | **str** | The ID of the Nylas organization that owns the list. Read-only; derived from the authenticated API key. | [optional] 
**created_at** | **int** | When the list was created, in seconds using the Unix timestamp format. | [optional] 
**updated_at** | **int** | When the list was last updated, in seconds using the Unix timestamp format. | [optional] 

## Example

```python
from nylas_python_sdk.models.list_object import ListObject

# TODO update the JSON string below
json = "{}"
# create an instance of ListObject from a JSON string
list_object_instance = ListObject.from_json(json)
# print the JSON string representation of the object
print(ListObject.to_json())

# convert the object into a dict
list_object_dict = list_object_instance.to_dict()
# create an instance of ListObject from a dict
list_object_from_dict = ListObject.from_dict(list_object_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


