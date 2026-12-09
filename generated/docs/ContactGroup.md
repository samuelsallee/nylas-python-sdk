# ContactGroup


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**grant_id** | **str** | The ID of grant for the connected user. | [optional] [readonly] 
**group_type** | **str** | The Contact Group type. | [optional] 
**id** | **str** | A globally unique object identifier for Microsoft accounts. An email address for Google accounts. | [optional] 
**name** | **str** | The Contact Group display name. | [optional] 
**object** | **str** | The response object type. | [optional] 
**path** | **str** | The Contact Group&#39;s path. | [optional] 

## Example

```python
from nylas_python_sdk.models.contact_group import ContactGroup

# TODO update the JSON string below
json = "{}"
# create an instance of ContactGroup from a JSON string
contact_group_instance = ContactGroup.from_json(json)
# print the JSON string representation of the object
print(ContactGroup.to_json())

# convert the object into a dict
contact_group_dict = contact_group_instance.to_dict()
# create an instance of ContactGroup from a dict
contact_group_from_dict = ContactGroup.from_dict(contact_group_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


