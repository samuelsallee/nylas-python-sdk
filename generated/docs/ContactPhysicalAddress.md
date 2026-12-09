# ContactPhysicalAddress

An array of physical addresses associated with the contact. Different providers may have different limits on the number of physical addresses.  - iCloud/Yahoo: multiple physical addresses per contact. - IMAP: at most one physical address per contact. - Microsoft/EWS: at most one physical address per contact per type.  See [Contacts limitations](/docs/v3/email/contacts/#contacts-limitations) for more information.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**city** | **str** | The town or city in which the contact is located. | [optional] 
**country** | **str** | The country in which the contact is located. | [optional] 
**postal_code** | **str** | The postal code of a location associated with the contact. | [optional] 
**state** | **str** | The state or province in which the contact is located. | [optional] 
**street_address** | **str** | The street address of a location associated with the contact (for example, their work). | [optional] 
**type** | **str** | The physical address type. | 

## Example

```python
from nylas_python_sdk.models.contact_physical_address import ContactPhysicalAddress

# TODO update the JSON string below
json = "{}"
# create an instance of ContactPhysicalAddress from a JSON string
contact_physical_address_instance = ContactPhysicalAddress.from_json(json)
# print the JSON string representation of the object
print(ContactPhysicalAddress.to_json())

# convert the object into a dict
contact_physical_address_dict = contact_physical_address_instance.to_dict()
# create an instance of ContactPhysicalAddress from a dict
contact_physical_address_from_dict = ContactPhysicalAddress.from_dict(contact_physical_address_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


