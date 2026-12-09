# Draft

A draft of a message. You can edit a draft until you send it as a message.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**bcc** | [**List[MessageParticipant]**](MessageParticipant.md) | The name/email address pairs of the recipients to be BCC&#39;d. | [optional] 
**body** | **str** | The body of the draft as either plain-text or HTML content. If the draft has both plain-text and HTML, Nylas returns the HTML version. | [optional] 
**cc** | [**List[MessageParticipant]**](MessageParticipant.md) | The name/email address pairs of the recipients to be CC&#39;d. | [optional] 
**created_at** | **int** | Unix timestamp in seconds that represents when the draft was created. Returned for Agent Account drafts. | [optional] 
**var_date** | **int** | Unix timestamp in seconds that represents the date of the draft. Returned for Google drafts. | [optional] 
**attachments** | [**List[Attachment]**](Attachment.md) | An array of Attachment objects. For Google, linked Google Drive files are not included. For Microsoft, linked One Drive files are not included. | [optional] 
**folders** | **List[str]** | A list of folder IDs. For Microsoft, only a single folder is supported. For Google, multiple folders may exist. | [optional] 
**var_from** | [**List[MessageParticipantResponse]**](MessageParticipantResponse.md) | An array containing a single name/email address pair, to set as the &#x60;From&#x60; header. | [optional] 
**grant_id** | **str** | The ID of grant for the connected user. | [optional] [readonly] 
**id** | **str** | A globally unique object identifier for Microsoft accounts. An email address for Google accounts. | [optional] 
**metadata** | **Dict[str, str]** | The metadata associated with the object. For more information, see [Metadata](/docs/reference/api/#metadata). | [optional] 
**object** | **str** | The object type of the response. In this case, &#x60;draft&#x60;. | [optional] 
**reply_to_message_id** | **str** | The ID of the message that the draft replies to. Returned when the draft is a reply. | [optional] 
**reply_to** | [**List[MessageParticipant]**](MessageParticipant.md) | An array of name/email address pairs that should receive replies to the message. | [optional] 
**snippet** | **str** | A short snippet of the message body (the first 100 characters, with any HTML tags removed). This is useful for displaying a preview of a draft message. | [optional] 
**starred** | **bool** | When &#x60;true&#x60;, shows that the Draft has been starred by the user. For EWS, this is only supported for Microsoft Exchange 2010 or later. | [optional] 
**subject** | **str** | The subject line of the draft. | [optional] 
**thread_id** | **str** | A reference to the parent Thread object. If this is a new draft, the thread is empty. | [optional] 
**to** | [**List[MessageParticipant]**](MessageParticipant.md) | The name/email address pairs of the recipients. When the draft has no recipients, this field is an empty array or isn&#39;t returned. | [optional] 
**tracking_options** | [**DraftTrackingOptions**](DraftTrackingOptions.md) |  | [optional] 
**unread** | **bool** | If &#x60;true&#x60;, shows that the draft has not been read by the user. Returned for Google drafts. | [optional] 
**updated_at** | **int** | Unix timestamp in seconds that represents when the draft was last updated. Returned for Agent Account drafts. | [optional] 

## Example

```python
from nylas_python_sdk.models.draft import Draft

# TODO update the JSON string below
json = "{}"
# create an instance of Draft from a JSON string
draft_instance = Draft.from_json(json)
# print the JSON string representation of the object
print(Draft.to_json())

# convert the object into a dict
draft_dict = draft_instance.to_dict()
# create an instance of Draft from a dict
draft_from_dict = Draft.from_dict(draft_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


