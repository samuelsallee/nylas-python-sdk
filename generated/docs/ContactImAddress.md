# ContactImAddress

An array of the contact's instant messaging (IM) addresses. Different providers may have different limits on the number of IM addresses.  - iCloud/Yahoo: multiple IM addresses per contact. - IMAP: at most one IM address per contact. - Microsoft/EWS: at most three IM addresses per contact.  See [Contacts limitations](/docs/v3/email/contacts/#contacts-limitations) for more information.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**im_address** | **str** | The contact&#39;s IM address. | 
**type** | **str** | The protocol for the IM address. | [optional] 

## Example

```python
from nylas_python_sdk.models.contact_im_address import ContactImAddress

# TODO update the JSON string below
json = "{}"
# create an instance of ContactImAddress from a JSON string
contact_im_address_instance = ContactImAddress.from_json(json)
# print the JSON string representation of the object
print(ContactImAddress.to_json())

# convert the object into a dict
contact_im_address_dict = contact_im_address_instance.to_dict()
# create an instance of ContactImAddress from a dict
contact_im_address_from_dict = ContactImAddress.from_dict(contact_im_address_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


