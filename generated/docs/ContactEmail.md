# ContactEmail

An array of the contact's email addresses. Different providers may have different limits on the number of email addresses.  - iCloud: multiple email addresses per contact. - IMAP/Yahoo: at most one email address per contact. - Microsoft/EWS: at most three email addresses per contact.  See [Contacts limitations](/docs/v3/email/contacts/#contacts-limitations) for more information.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**email** | **str** | The contact&#39;s email address. | 
**type** | **str** | (Google, IMAP, iCloud, and Yahoo only) The email address type. Common values are &#x60;work&#x60;, &#x60;home&#x60;, and &#x60;other&#x60;. Google accepts custom values and returns them as sent. | [optional] 

## Example

```python
from nylas_python_sdk.models.contact_email import ContactEmail

# TODO update the JSON string below
json = "{}"
# create an instance of ContactEmail from a JSON string
contact_email_instance = ContactEmail.from_json(json)
# print the JSON string representation of the object
print(ContactEmail.to_json())

# convert the object into a dict
contact_email_dict = contact_email_instance.to_dict()
# create an instance of ContactEmail from a dict
contact_email_from_dict = ContactEmail.from_dict(contact_email_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


