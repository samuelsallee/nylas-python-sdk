# PostContactRequest


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**birthday** | **str** | The contact&#39;s birthday in [ISO-8601 format](https://en.wikipedia.org/wiki/ISO_8601#Calendar_dates). | [optional] 
**company_name** | **str** | The name of the company that the contact is affiliated with (for example, their workplace). | [optional] 
**emails** | [**List[ContactEmail]**](ContactEmail.md) |  | [optional] 
**given_name** | **str** | The contact&#39;s given name. | [optional] 
**groups** | [**List[ContactGroupId]**](ContactGroupId.md) | The IDs of existing explicit provider-backed groups that the contact should belong to. Address-book containers and aggregate views such as iCloud All Contacts are not groups. | [optional] 
**im_addresses** | [**List[ContactImAddress]**](ContactImAddress.md) |  | [optional] 
**job_title** | **str** | The contact&#39;s occupation or job title. | [optional] 
**manager_name** | **str** | The name of the contact&#39;s manager. Native iCloud and Yahoo CardDAV contacts don&#39;t support this field. See [Contacts limitations](/docs/v3/email/contacts/#contacts-limitations) for more information. | [optional] 
**metadata** | **Dict[str, str]** | The metadata associated with the object. For more information, see [Metadata](/docs/reference/api/#metadata). | [optional] 
**middle_name** | **str** | The contact&#39;s middle name. | [optional] 
**nickname** | **str** | A custom nickname for the contact. | [optional] 
**notes** | **str** | Notes about with the contact (for example, their favorite food). | [optional] 
**office_location** | **str** | The location of the office where the contact works. Native iCloud and Yahoo CardDAV contacts don&#39;t support this field. See [Contacts limitations](/docs/v3/email/contacts/#contacts-limitations) for more information. | [optional] 
**phone_numbers** | [**List[ContactPhoneNumber]**](ContactPhoneNumber.md) |  | [optional] 
**physical_addresses** | [**List[ContactPhysicalAddress]**](ContactPhysicalAddress.md) |  | [optional] 
**suffix** | **str** | (Not supported for EWS) The suffix of a contact&#39;s name, if applicable. | [optional] 
**source** | **str** | Contacts created through the API are saved to the provider address book. | [optional] [default to 'address_book']
**surname** | **str** | The contact&#39;s surname. | [optional] 
**web_pages** | [**List[ContactWebPage]**](ContactWebPage.md) | An array of the contact&#39;s websites. Different providers may have different limits on the number of web pages. - Google/iCloud/Yahoo: multiple web pages per contact. - IMAP: at most one web page per contact. - Microsoft/EWS: at most one web page per contact. The type must be &#x60;work&#x60;. | [optional] 

## Example

```python
from nylas_python_sdk.models.post_contact_request import PostContactRequest

# TODO update the JSON string below
json = "{}"
# create an instance of PostContactRequest from a JSON string
post_contact_request_instance = PostContactRequest.from_json(json)
# print the JSON string representation of the object
print(PostContactRequest.to_json())

# convert the object into a dict
post_contact_request_dict = post_contact_request_instance.to_dict()
# create an instance of PostContactRequest from a dict
post_contact_request_from_dict = PostContactRequest.from_dict(post_contact_request_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


