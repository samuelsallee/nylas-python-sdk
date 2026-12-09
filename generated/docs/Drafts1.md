# Drafts1

A draft of a message. You can edit a draft until you send it as a message.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**bcc** | [**List[MessageParticipant]**](MessageParticipant.md) | The name/email address pairs of the recipients to be BCC&#39;d. | [optional] 
**body** | **str** | The body of the draft, in HTML format. | [optional] 
**cc** | [**List[MessageParticipant]**](MessageParticipant.md) | The name/email address pairs of the recipients to be CC&#39;d. | [optional] 
**tracking_options** | [**DraftsTrackingOptions**](DraftsTrackingOptions.md) |  | [optional] 
**attachments** | [**List[Drafts1AttachmentsInner]**](Drafts1AttachmentsInner.md) | An array of file attachments to include in the draft. You can use either the &#x60;application/json&#x60; or &#x60;multipart/form-data&#x60; schema, depending on attachment size. The &#x60;application/json&#x60; format is limited to 3MB including the message body, and the &#x60;content&#x60; must be Base64 encoded. The &#x60;multipart/form-data&#x60; format size is limited by the provider to 25MB.  See [Attachments](/#tag--Attachments) for more information. | [optional] 
**reply_to** | [**List[MessageParticipant]**](MessageParticipant.md) | An array of name/email address pairs that should receive replies to the message. This is used to set an alternative &#x60;Reply-To&#x60; header in the sent message. Not all providers support setting this in a draft. | [optional] 
**starred** | **bool** | If &#x60;true&#x60;, the draft is starred. | [optional] 
**subject** | **str** | The subject line of the draft. | [optional] 
**to** | [**List[MessageParticipant]**](MessageParticipant.md) | The name/email address pairs of the recipients. | [optional] 
**metadata** | **Dict[str, str]** | The metadata associated with the object. For more information, see [Metadata](/docs/reference/api/#metadata). | [optional] 
**template** | [**SendMessageRequestTemplate**](SendMessageRequestTemplate.md) |  | [optional] 
**signature_id** | **str** | The ID of a [signature](/docs/v3/email/signatures/) to append to the draft body. Nylas inserts the signature after a line break at the end of the body. For Agent Account grants, include &#x60;body&#x60; or &#x60;template&#x60; in the same request, or Nylas returns a &#x60;400&#x60; error. For all other grants, Nylas appends the signature to the draft&#39;s existing body when you omit &#x60;body&#x60;. If the signature doesn&#39;t exist, Nylas returns a &#x60;Signature not found&#x60; error. | [optional] 

## Example

```python
from nylas_python_sdk.models.drafts1 import Drafts1

# TODO update the JSON string below
json = "{}"
# create an instance of Drafts1 from a JSON string
drafts1_instance = Drafts1.from_json(json)
# print the JSON string representation of the object
print(Drafts1.to_json())

# convert the object into a dict
drafts1_dict = drafts1_instance.to_dict()
# create an instance of Drafts1 from a dict
drafts1_from_dict = Drafts1.from_dict(drafts1_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


