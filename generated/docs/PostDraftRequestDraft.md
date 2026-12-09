# PostDraftRequestDraft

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
**thread_id** | **str** | A reference to the parent Thread object. If you&#39;re creating a new draft, leave this empty. | [optional] 
**to** | [**List[MessageParticipant]**](MessageParticipant.md) | The name/email address pairs of the recipients. | [optional] 
**custom_headers** | [**List[DraftsCustomHeadersInner]**](DraftsCustomHeadersInner.md) | An array of custom headers to add to the message. | [optional] 
**metadata** | **Dict[str, str]** | The metadata associated with the object. For more information, see [Metadata](/docs/reference/api/#metadata). | [optional] 
**template** | [**SendMessageRequestTemplate**](SendMessageRequestTemplate.md) |  | [optional] 
**signature_id** | **str** | The ID of a [signature](/docs/v3/email/signatures/) to append to the draft body. Nylas inserts the signature after a line break at the end of the body. Only one signature can be used per draft. | [optional] 

## Example

```python
from nylas_python_sdk.models.post_draft_request_draft import PostDraftRequestDraft

# TODO update the JSON string below
json = "{}"
# create an instance of PostDraftRequestDraft from a JSON string
post_draft_request_draft_instance = PostDraftRequestDraft.from_json(json)
# print the JSON string representation of the object
print(PostDraftRequestDraft.to_json())

# convert the object into a dict
post_draft_request_draft_dict = post_draft_request_draft_instance.to_dict()
# create an instance of PostDraftRequestDraft from a dict
post_draft_request_draft_from_dict = PostDraftRequestDraft.from_dict(post_draft_request_draft_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


