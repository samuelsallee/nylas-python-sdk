# Drafts

A draft of a message. You can edit a draft until you send it as a message.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**bcc** | [**List[MessageParticipant]**](MessageParticipant.md) | The name/email address pairs of the recipients to be BCC&#39;d. | [optional] 
**body** | **str** | The body of the draft, in HTML format. | [optional] 
**cc** | [**List[MessageParticipant]**](MessageParticipant.md) | The name/email address pairs of the recipients to be CC&#39;d. | [optional] 
**tracking_options** | [**DraftsTrackingOptions**](DraftsTrackingOptions.md) |  | [optional] 
**attachments** | [**List[DraftsAttachmentsInner]**](DraftsAttachmentsInner.md) | An array of file attachments to include in the draft. You can use either the &#x60;application/json&#x60; or &#x60;multipart/form-data&#x60; schema, depending on the size of the attachment.  The &#x60;application/json&#x60; schema is limited to 3MB, including the message body. The &#x60;content&#x60; must be Base64-encoded.  The &#x60;multipart/form-data&#x60; schema is limited by the provider to 25MB. See the [Attachments references](/docs/reference/api/attachments/) for more information. | [optional] 
**var_from** | [**List[MessageParticipant]**](MessageParticipant.md) | An array that contains a single name and email address pair that Nylas sets as the &#x60;from&#x60; header. By default, Nylas uses the email address associated with the &#x60;grant_id&#x60;.  Nylas supports multiple &#x60;from&#x60; addresses for email aliases only. | [optional] 
**is_plaintext** | **bool** | When &#x60;true&#x60;, the message body is sent as plain text and the MIME data doesn&#39;t include the HTML version of the message. When &#x60;false&#x60;, the message body is sent as HTML. | [optional] [default to False]
**reply_to** | [**List[MessageParticipant]**](MessageParticipant.md) | An array of name/email address pairs that should receive replies to the message. This is used to set an alternative &#x60;Reply-To&#x60; header in the sent message. Not all providers support setting this in a draft. | [optional] 
**reply_to_message_id** | **str** | The unique identifier of the message to which you want to draft a reply. | [optional] 
**starred** | **bool** | If &#x60;true&#x60;, the draft is starred. | [optional] 
**subject** | **str** | The subject line of the draft. | [optional] 
**to** | [**List[MessageParticipant]**](MessageParticipant.md) | The name/email address pairs of the recipients. | [optional] 
**custom_headers** | [**List[DraftsCustomHeadersInner]**](DraftsCustomHeadersInner.md) | An array of custom headers to add to the message. | [optional] 
**metadata** | **Dict[str, str]** | The metadata associated with the object. For more information, see [Metadata](/docs/reference/api/#metadata). | [optional] 
**template** | [**SendMessageRequestTemplate**](SendMessageRequestTemplate.md) |  | [optional] 
**signature_id** | **str** | The ID of a [signature](/docs/v3/email/signatures/) to append to the draft body. Nylas inserts the signature after a line break at the end of the body. Only one signature can be used per draft. | [optional] 

## Example

```python
from nylas_python_sdk.models.drafts import Drafts

# TODO update the JSON string below
json = "{}"
# create an instance of Drafts from a JSON string
drafts_instance = Drafts.from_json(json)
# print the JSON string representation of the object
print(Drafts.to_json())

# convert the object into a dict
drafts_dict = drafts_instance.to_dict()
# create an instance of Drafts from a dict
drafts_from_dict = Drafts.from_dict(drafts_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


