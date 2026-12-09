# ContactPhoneNumber

An array of phone numbers associated with the contact. Different providers may have different limits on the number of phone numbers.  - iCloud/Yahoo: multiple phone numbers per contact. - IMAP: at most one phone number per contact. - Microsoft: at most two home phone numbers, two work phone numbers, and one mobile phone number. - EWS: at most two home phone numbers, two work phone numbers, one mobile phone number, and one   other phone number.  See [Contacts limitations](/docs/v3/email/contacts/#contacts-limitations) for more information.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**number** | **str** | The contact&#39;s phone number, including its [country code](https://www.itu.int/oth/T0202.aspx?parent&#x3D;T0202). | 
**type** | **str** | The phone number type. &#x60;mobile&#x60; is supported for Google, Microsoft Graph, iCloud, and Yahoo. &#x60;other&#x60; is supported for Google, EWS, iCloud, and Yahoo. | [optional] 

## Example

```python
from nylas_python_sdk.models.contact_phone_number import ContactPhoneNumber

# TODO update the JSON string below
json = "{}"
# create an instance of ContactPhoneNumber from a JSON string
contact_phone_number_instance = ContactPhoneNumber.from_json(json)
# print the JSON string representation of the object
print(ContactPhoneNumber.to_json())

# convert the object into a dict
contact_phone_number_dict = contact_phone_number_instance.to_dict()
# create an instance of ContactPhoneNumber from a dict
contact_phone_number_from_dict = ContactPhoneNumber.from_dict(contact_phone_number_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


