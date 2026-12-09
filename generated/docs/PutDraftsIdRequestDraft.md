# PutDraftsIdRequestDraft

A draft of a message. You can edit a draft until you send it as a message.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**bcc** | [**List[MessageParticipant]**](MessageParticipant.md) | The name/email address pairs of the recipients to be BCC&#39;d. | [optional] 
**body** | **str** | The body of the draft, in HTML format. | [optional] 
**cc** | [**List[MessageParticipant]**](MessageParticipant.md) | The name/email address pairs of the recipients to be CC&#39;d. | [optional] 
**tracking_options** | [**DraftsTrackingOptions**](DraftsTrackingOptions.md) |  | [optional] 
**reply_to** | [**List[MessageParticipant]**](MessageParticipant.md) | An array of name/email address pairs that should receive replies to the message. This is used to set an alternative &#x60;Reply-To&#x60; header in the sent message. Not all providers support setting this in a draft. | [optional] 
**starred** | **bool** | If &#x60;true&#x60;, the draft is starred. | [optional] 
**subject** | **str** | The subject line of the draft. | [optional] 
**thread_id** | **str** | A reference to the parent Thread object. | [optional] 
**to** | [**List[MessageParticipant]**](MessageParticipant.md) | The name/email address pairs of the recipients. | [optional] 
**metadata** | **Dict[str, str]** | The metadata associated with the object. For more information, see [Metadata](/docs/reference/api/#metadata). | [optional] 
**template** | [**SendMessageRequestTemplate**](SendMessageRequestTemplate.md) |  | [optional] 
**signature_id** | **str** | The ID of a [signature](/docs/v3/email/signatures/) to append to the draft body. Nylas inserts the signature after a line break at the end of the body. For Agent Account grants, include &#x60;body&#x60; or &#x60;template&#x60; in the same request, or Nylas returns a &#x60;400&#x60; error. For all other grants, Nylas appends the signature to the draft&#39;s existing body when you omit &#x60;body&#x60;. If the signature doesn&#39;t exist, Nylas returns a &#x60;Signature not found&#x60; error. | [optional] 

## Example

```python
from nylas_python_sdk.models.put_drafts_id_request_draft import PutDraftsIdRequestDraft

# TODO update the JSON string below
json = "{}"
# create an instance of PutDraftsIdRequestDraft from a JSON string
put_drafts_id_request_draft_instance = PutDraftsIdRequestDraft.from_json(json)
# print the JSON string representation of the object
print(PutDraftsIdRequestDraft.to_json())

# convert the object into a dict
put_drafts_id_request_draft_dict = put_drafts_id_request_draft_instance.to_dict()
# create an instance of PutDraftsIdRequestDraft from a dict
put_drafts_id_request_draft_from_dict = PutDraftsIdRequestDraft.from_dict(put_drafts_id_request_draft_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


