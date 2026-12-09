# ContactWithPicture


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**birthday** | **str** | The contact&#39;s birthday in [ISO-8601 format](https://en.wikipedia.org/wiki/ISO_8601#Calendar_dates). | [optional] 
**company_name** | **str** | The name of the company that the contact is affiliated with (for example, their workplace). | [optional] 
**created_at** | **int** | When the contact was created, in seconds using the Unix timestamp format. Returned for Agent Account contacts. | [optional] 
**emails** | [**List[ContactEmail]**](ContactEmail.md) | The contact&#39;s email addresses. May be &#x60;null&#x60; if the contact has no email addresses. Treat &#x60;null&#x60; the same as an empty array. | [optional] 
**given_name** | **str** | The contact&#39;s given name. | [optional] 
**grant_id** | **str** | The ID of grant for the connected user. | [optional] [readonly] 
**groups** | [**List[ContactGroupId]**](ContactGroupId.md) | The contact&#39;s explicit provider-backed group memberships. Address-book containers and aggregate views such as iCloud All Contacts are not groups. May be &#x60;null&#x60; if the contact has no group memberships. Treat &#x60;null&#x60; the same as an empty array. | [optional] 
**id** | **str** | A globally unique object identifier for Microsoft accounts. An email address for Google accounts. | [optional] 
**im_addresses** | [**List[ContactImAddress]**](ContactImAddress.md) | The contact&#39;s IM addresses. May be &#x60;null&#x60; if the contact has no IM addresses. Treat &#x60;null&#x60; the same as an empty array. | [optional] 
**job_title** | **str** | The contact&#39;s occupation or job title. | [optional] 
**manager_name** | **str** | The name of the contact&#39;s manager. Native iCloud and Yahoo CardDAV contacts don&#39;t support this field. See [Contacts limitations](/docs/v3/email/contacts/#contacts-limitations) for more information. | [optional] 
**metadata** | **Dict[str, str]** | The metadata associated with the object. For more information, see [Metadata](/docs/reference/api/#metadata). | [optional] 
**middle_name** | **str** | The contact&#39;s middle name. | [optional] 
**nickname** | **str** | A custom nickname for the contact. | [optional] 
**notes** | **str** | Notes about with the contact (for example, their favorite food). | [optional] 
**object** | **str** | The response object type. | [optional] 
**office_location** | **str** | The location of the office where the contact works. Native iCloud and Yahoo CardDAV contacts don&#39;t support this field. See [Contacts limitations](/docs/v3/email/contacts/#contacts-limitations) for more information. | [optional] 
**phone_numbers** | [**List[ContactPhoneNumber]**](ContactPhoneNumber.md) | The contact&#39;s phone numbers. May be &#x60;null&#x60; if the contact has no phone numbers. Treat &#x60;null&#x60; the same as an empty array. | [optional] 
**physical_addresses** | [**List[ContactPhysicalAddress]**](ContactPhysicalAddress.md) | The contact&#39;s physical addresses. May be &#x60;null&#x60; if the contact has no physical addresses. Treat &#x60;null&#x60; the same as an empty array. | [optional] 
**picture_url** | **str** | A URL that links to the contact&#39;s picture. Native iCloud and Yahoo CardDAV contacts don&#39;t support profile pictures. See [Contacts limitations](/docs/v3/email/contacts/#contacts-limitations) for more information. | [optional] 
**source** | [**ContactSource**](ContactSource.md) |  | [optional] 
**suffix** | **str** | (Not supported for EWS) The suffix of a contact&#39;s name, if applicable. | [optional] 
**surname** | **str** | The contact&#39;s surname. | [optional] 
**updated_at** | **int** | When the contact was last updated, in seconds using the Unix timestamp format. Omitted when the provider doesn&#39;t report it. | [optional] 
**web_pages** | [**List[ContactWebPage]**](ContactWebPage.md) | The contact&#39;s web pages. May be &#x60;null&#x60; if the contact has no web pages. Treat &#x60;null&#x60; the same as an empty array. | [optional] 
**picture** | **str** | The contact&#39;s picture, represented as a Base64-encoded data URI that starts with &#x60;data:image/jpeg;base64,&#x60; or &#x60;data:image/png;base64,&#x60;. Native iCloud and Yahoo CardDAV contacts don&#39;t support profile pictures. See [Contacts limitations](/docs/v3/email/contacts/#contacts-limitations) for more information. | [optional] 

## Example

```python
from nylas_python_sdk.models.contact_with_picture import ContactWithPicture

# TODO update the JSON string below
json = "{}"
# create an instance of ContactWithPicture from a JSON string
contact_with_picture_instance = ContactWithPicture.from_json(json)
# print the JSON string representation of the object
print(ContactWithPicture.to_json())

# convert the object into a dict
contact_with_picture_dict = contact_with_picture_instance.to_dict()
# create an instance of ContactWithPicture from a dict
contact_with_picture_from_dict = ContactWithPicture.from_dict(contact_with_picture_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


