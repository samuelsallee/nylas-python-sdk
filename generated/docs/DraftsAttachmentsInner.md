# DraftsAttachmentsInner


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**filename** | **str** |  | [optional] 
**content** | **str** | Must be Base64-encoded if using the &#x60;application/json&#x60; schema. Use binary format if using &#x60;multipart/form-data&#x60;. | [optional] 
**content_type** | **str** | The [MIME type](https://developer.mozilla.org/en-US/docs/Web/HTTP/Basics_of_HTTP/MIME_types/Common_types) of the attachment, used by the email client to determine how to display the attachment. If you don&#39;t provide a type, Nylas infers it from the file name. | [optional] 
**content_id** | **str** | (Inline attachments only) The alphanumeric &#x60;cid&#x60; from the &#x60;&lt;img&gt;&#x60; tag in the email&#39;s HTML. For example, you might see something like &#x60;&lt;img src&#x3D;\\\&quot;cid:ce9b9547-9eeb-43b2-ac4e-58768bdf04e4\\\&quot;&gt;&#x60; in the message body. | [optional] 
**content_disposition** | **str** | (Not supported for Microsoft and EWS) The content disposition of the attachment. Usually, this is &#x60;inline&#x60; or &#x60;attachment&#x60; followed by the file name. | [optional] 

## Example

```python
from nylas_python_sdk.models.drafts_attachments_inner import DraftsAttachmentsInner

# TODO update the JSON string below
json = "{}"
# create an instance of DraftsAttachmentsInner from a JSON string
drafts_attachments_inner_instance = DraftsAttachmentsInner.from_json(json)
# print the JSON string representation of the object
print(DraftsAttachmentsInner.to_json())

# convert the object into a dict
drafts_attachments_inner_dict = drafts_attachments_inner_instance.to_dict()
# create an instance of DraftsAttachmentsInner from a dict
drafts_attachments_inner_from_dict = DraftsAttachmentsInner.from_dict(drafts_attachments_inner_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


