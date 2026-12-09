# SendMessageRequestAttachmentsInner


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**content** | **str** | The Base64-encoded file content. See [Working with email attachments](/docs/v3/email/attachments/#attachment-schemas-and-size-limits) for more information. | [optional] 
**content_disposition** | **str** | (Not supported for Microsoft and EWS) The content disposition of the file. Usually, this is &#x60;inline&#x60; or &#x60;attachment&#x60;, followed by the file name. | [optional] 
**content_id** | **str** | (Inline attachments only) The alphanumeric &#x60;cid&#x60; from the &#x60;&lt;img&gt;&#x60; tag in the HTML message body. To avoid unexpected behavior in threads, make sure to use unique CIDs across messages of a thread. | [optional] 
**content_type** | **str** | The [MIME type](https://developer.mozilla.org/en-US/docs/Web/HTTP/Basics_of_HTTP/MIME_types/Common_types) of the file. This is used by the email client to determine how to display the attachment. | [optional] 
**filename** | **str** | The file name. | [optional] 

## Example

```python
from nylas_python_sdk.models.send_message_request_attachments_inner import SendMessageRequestAttachmentsInner

# TODO update the JSON string below
json = "{}"
# create an instance of SendMessageRequestAttachmentsInner from a JSON string
send_message_request_attachments_inner_instance = SendMessageRequestAttachmentsInner.from_json(json)
# print the JSON string representation of the object
print(SendMessageRequestAttachmentsInner.to_json())

# convert the object into a dict
send_message_request_attachments_inner_dict = send_message_request_attachments_inner_instance.to_dict()
# create an instance of SendMessageRequestAttachmentsInner from a dict
send_message_request_attachments_inner_from_dict = SendMessageRequestAttachmentsInner.from_dict(send_message_request_attachments_inner_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


