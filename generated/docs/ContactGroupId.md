# ContactGroupId


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**id** | **str** | A globally unique object identifier for Microsoft accounts. An email address for Google accounts. | 

## Example

```python
from nylas_python_sdk.models.contact_group_id import ContactGroupId

# TODO update the JSON string below
json = "{}"
# create an instance of ContactGroupId from a JSON string
contact_group_id_instance = ContactGroupId.from_json(json)
# print the JSON string representation of the object
print(ContactGroupId.to_json())

# convert the object into a dict
contact_group_id_dict = contact_group_id_instance.to_dict()
# create an instance of ContactGroupId from a dict
contact_group_id_from_dict = ContactGroupId.from_dict(contact_group_id_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


