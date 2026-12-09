# AttachmentMetadata

Metadata for a file attached to an email message.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**id** | **str** | A globally unique object identifier for Microsoft accounts. An email address for Google accounts. | [optional] 
**content_type** | **str** | The [MIME type](https://developer.mozilla.org/en-US/docs/Web/HTTP/Basics_of_HTTP/MIME_types/Common_types) of the attachment, used by the email client to determine how to display the attachment. If you don&#39;t provide a type, Nylas infers it from the file name. The value of this field is exactly the same as the email attachment&#39;s &#x60;Content-Type&#x60; header. The provider might set additional parameters, such as &#x60;name&#x60; and &#x60;charset&#x60;.  Nylas returns an empty &#x60;content_type&#x60; field if an attachment file name contains non-ASCII characters (for example, accented characters like &#x60;ü&#x60;). This is because Google can&#39;t detect its content type. | [optional] 
**filename** | **str** | The file name of the attachment. | [optional] 
**grant_id** | **str** | The ID of grant for the connected user. | [optional] [readonly] 
**content_id** | **str** | (Inline attachments only) The alphanumeric &#x60;cid&#x60; from the &#x60;&lt;img&gt;&#x60; tag in the message&#39;s HTML. For example, you might see something like &#x60;&lt;img src&#x3D;\\\&quot;cid:ce9b9547-9eeb-43b2-ac4e-58768bdf04e4\\\&quot;&gt;&#x60; in the message body. | [optional] 
**content_disposition** | **str** | (Not supported for Microsoft and EWS) The content disposition of the attachment. Usually, this is &#x60;inline&#x60; or &#x60;attachment&#x60; followed by the file name (for example, &#x60;inline; filename&#x3D;\&quot;some-image.jpeg\&quot;&#x60;). | [optional] 
**is_inline** | **bool** | Whether the attachment is inline (embedded in the message body, such as an image). Agent Accounts don&#39;t return this field. Use &#x60;content_disposition&#x60; and &#x60;content_id&#x60; to identify inline attachments. | [optional] 
**size** | **int** | The size of the attachment, in bytes. | [optional] 

## Example

```python
from nylas_python_sdk.models.attachment_metadata import AttachmentMetadata

# TODO update the JSON string below
json = "{}"
# create an instance of AttachmentMetadata from a JSON string
attachment_metadata_instance = AttachmentMetadata.from_json(json)
# print the JSON string representation of the object
print(AttachmentMetadata.to_json())

# convert the object into a dict
attachment_metadata_dict = attachment_metadata_instance.to_dict()
# create an instance of AttachmentMetadata from a dict
attachment_metadata_from_dict = AttachmentMetadata.from_dict(attachment_metadata_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


