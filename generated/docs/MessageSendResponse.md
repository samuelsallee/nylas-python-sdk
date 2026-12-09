# MessageSendResponse


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**attachments** | [**List[Attachment]**](Attachment.md) | An array of Attachment objects. For google, linked Google Drive files are not included. For Microsoft, linked One Drive files are not included. | [optional] 
**bcc** | [**List[MessageParticipant]**](MessageParticipant.md) | An array of name/email address pairs that the message was BCC&#39;d to. For received messages, this is nearly always empty. | [optional] 
**body** | **str** | The body of the message. This field is the same as the &#x60;body&#x60; field in your request. | [optional] 
**cc** | [**List[MessageParticipant]**](MessageParticipant.md) | An array of name/email address pairs that the message was CC&#39;d to. | [optional] 
**created_at** | **int** | (Agent Accounts only) The time the message was created, in seconds using the Unix timestamp format. For a scheduled message that hasn&#39;t been sent, Nylas returns &#x60;0&#x60;. | [optional] 
**var_date** | **int** | Unix timestamp in seconds that represents when _the mail server_ received the message. This might be different from the unified &#x60;Date&#x60; header in a raw Message object. | [optional] 
**folders** | **List[str]** | The ID(s) of the folder(s) that the message appears in.  Microsoft messages can be in a single folder only. Google allows a single message to appear in multiple folders. | [optional] 
**var_from** | [**List[MessageParticipantResponse]**](MessageParticipantResponse.md) | A list of name/email address pairs that the message was sent from. This is usually one pair only, but can be many. | [optional] 
**grant_id** | **str** | The ID of grant for the connected user. | [optional] [readonly] 
**headers** | [**List[MessageHeader]**](MessageHeader.md) | An array of key-value pairs that contain the message headers. Nylas returns this field when you set the &#x60;fields&#x60; query parameter on the send request to either &#x60;include_headers&#x60; or &#x60;include_basic_headers&#x60;. This is supported for **synchronous** send only — the parameter has no effect when you set the &#x60;send_at&#x60; field on the request.  - &#x60;fields&#x3D;include_headers&#x60;: Returns the full set of headers on the response. - &#x60;fields&#x3D;include_basic_headers&#x60;: Returns only the three RFC threading headers (&#x60;Message-ID&#x60;,   &#x60;In-Reply-To&#x60;, &#x60;References&#x60;). Use this option when you only need to track message identity and   thread relationships — payload size is significantly smaller than &#x60;include_headers&#x60;.  A single message can sometimes have multiple headers with the same key name. Nylas adds all of the headers to the &#x60;headers&#x60; array without merging or de-duplicating the data. When the headers contain encoded data, Nylas adds it to the &#x60;headers&#x60; array without decoding it. If you need the decoded data, you need to build decoding logic into your project.  Some headers might contain raw MIME information (for example, &#x60;&#x3D;?Windows-1252?Q?Re:_Candidature_de_Mme_Leyah_Miller?&#x3D;&#x60;). | [optional] 
**id** | **str** | A globally unique object identifier for Microsoft accounts. An email address for Google accounts. | [optional] 
**object** | **str** | The object type of the response (in this case, &#x60;message&#x60;). | [optional] 
**reply_to** | [**List[MessageParticipant]**](MessageParticipant.md) | An array of name/email address pairs that should receive replies to the message. | [optional] 
**reply_to_message_id** | **str** | The unique identifier of the message to which you want to draft a reply. | [optional] 
**send_at** | **int** | For scheduled messages, when Nylas will send the message, in seconds using the Unix timestamp format. | [optional] 
**schedule_id** | **str** | The ID of the scheduled message. Nylas returns the &#x60;schedule_id&#x60; if &#x60;send_at&#x60; is set. | [optional] 
**snippet** | **str** | A short snippet (the first 100 characters, with HTML tags removed) of the message body. This is useful for displaying a preview of the message. | [optional] 
**starred** | **bool** | When &#x60;true&#x60;, shows that the message has been starred by the user. For EWS, this is only supported for Microsoft Exchange 2010 or later. | [optional] 
**subject** | **str** | The subject of the message. | [optional] 
**thread_id** | **str** | A reference to the parent Thread object. Every message is associated with a thread, whether that thread contains only one message or many. If this is a new message, Nylas assigns a &#x60;thread_id&#x60; to it. | [optional] 
**tracking_options** | [**MessageTrackingOptions**](MessageTrackingOptions.md) |  | [optional] 
**to** | [**List[MessageParticipant]**](MessageParticipant.md) | An array of name/email address pairs that the message was sent to. | [optional] 
**unread** | **bool** | When &#x60;true&#x60;, shows that the message has not been read by the user. | [optional] 
**use_draft** | **bool** | (Google and Microsoft only) If &#x60;true&#x60; when scheduling a message, Nylas saves the message in the user&#39;s Drafts folder until it&#39;s sent. For more information, see [Schedule messages to send in the future](/docs/v3/email/scheduled-send/). | [optional] [default to False]

## Example

```python
from nylas_python_sdk.models.message_send_response import MessageSendResponse

# TODO update the JSON string below
json = "{}"
# create an instance of MessageSendResponse from a JSON string
message_send_response_instance = MessageSendResponse.from_json(json)
# print the JSON string representation of the object
print(MessageSendResponse.to_json())

# convert the object into a dict
message_send_response_dict = message_send_response_instance.to_dict()
# create an instance of MessageSendResponse from a dict
message_send_response_from_dict = MessageSendResponse.from_dict(message_send_response_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


