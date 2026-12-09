# InlineObject33DataInner


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**attachments** | [**List[Attachment]**](Attachment.md) | An array of Attachment objects. For Google, linked Google Drive files are not included. For Microsoft, linked OneDrive files are not included. | [optional] 
**bcc** | [**List[MessageParticipant]**](MessageParticipant.md) | An array of name/email address pairs that the message was BCC&#39;d to. For received messages, this is nearly always empty. | [optional] 
**body** | **str** | The body of the message as either plain-text or HTML content. If the message has both plain-text and HTML, Nylas returns the HTML version. | [optional] 
**cc** | [**List[MessageParticipant]**](MessageParticipant.md) | An array of name/email address pairs that the message was CC&#39;d to. | [optional] 
**created_at** | **int** | (Agent Accounts only) The time the message was created, in seconds using the Unix timestamp format. | [optional] 
**var_date** | **int** | Unix timestamp in seconds that represents when _the mail server_ received the message. This might be different from the unified &#x60;Date&#x60; header in a raw Message object. | [optional] 
**folders** | **List[str]** | The IDs of the folders that the message appears in. Microsoft messages can be in a single folder only. Google allows a single message to appear in multiple folders. | [optional] 
**var_from** | [**List[MessageParticipantResponse]**](MessageParticipantResponse.md) | A list of name/email address pairs that the message was sent from. This is usually one pair only, but can be many. | [optional] 
**grant_id** | **str** | The ID of grant for the connected user. | [optional] [readonly] 
**headers** | [**List[MessageHeader]**](MessageHeader.md) | An array of key-value pairs that contain the message headers. Nylas returns this field when you set the &#x60;fields&#x60; query parameter to either &#x60;include_headers&#x60; or &#x60;include_basic_headers&#x60;.  - &#x60;fields&#x3D;include_headers&#x60;: Returns the full set of headers on the message. - &#x60;fields&#x3D;include_basic_headers&#x60;: Returns only the three RFC threading headers (&#x60;Message-ID&#x60;,   &#x60;In-Reply-To&#x60;, &#x60;References&#x60;). Use this option when you only need to track message identity and   thread relationships — payload size is significantly smaller than &#x60;include_headers&#x60;.  A single message can sometimes have multiple headers with the same key name. Nylas adds all of the headers to the &#x60;headers&#x60; array without merging or de-duplicating the data. When the headers contain encoded data, Nylas adds it to the &#x60;headers&#x60; array without decoding it. If you need the decoded data, you need to build decoding logic into your project.  Some headers might contain raw MIME information (for example, &#x60;&#x3D;?Windows-1252?Q?Re:_Candidature_de_Mme_Leyah_Miller?&#x3D;&#x60;). | [optional] 
**id** | **str** | A globally unique object identifier for Microsoft accounts. An email address for Google accounts. | [optional] 
**in_reply_to** | **str** | (EWS only) The ID of the message that this message replies to. This ID is the same as the &#x60;In-Reply-To&#x60; header. | [optional] 
**junk_reason** | [**MessageJunkReason**](MessageJunkReason.md) |  | [optional] 
**metadata** | **Dict[str, str]** | The metadata associated with the object. For more information, see [Metadata](/docs/reference/api/#metadata). | [optional] 
**object** | **str** | The object type of the response (in this case, &#x60;message&#x60;). | [optional] 
**raw_mime** | **str** | A Base64url-encoded string containing the message data (including the body content).  To get the raw MIME content for a message, set the &#x60;fields&#x60; query parameter to &#x60;raw_mime&#x60; in your request. When you request raw MIME data, Nylas returns the &#x60;grant_id&#x60;, &#x60;object&#x60;, &#x60;id&#x60;, and &#x60;raw_mime&#x60; fields only. | [optional] 
**reply_to** | [**List[MessageParticipant]**](MessageParticipant.md) | An array of name/email address pairs that should receive replies to the message. | [optional] 
**snippet** | **str** | A short snippet (the first 100 characters, with HTML tags removed) of the message body. This is useful for displaying a preview of the message. | [optional] 
**starred** | **bool** | If &#x60;true&#x60;, shows that the message has been starred by the user. For EWS, this is only supported on Microsoft Exchange 2010 or later. | [optional] 
**subject** | **str** | The subject of the message. | [optional] 
**thread_id** | **str** | A reference to the parent Thread object. Every message is associated with a thread, whether that thread contains one message or many. If the message is new, Nylas assigns a &#x60;thread_id&#x60; to it. | [optional] 
**to** | [**List[MessageParticipant]**](MessageParticipant.md) | An array of name/email address pairs that the message was sent to. | [optional] 
**tracking_options** | [**MessageTrackingOptions**](MessageTrackingOptions.md) |  | [optional] 
**unread** | **bool** | If &#x60;true&#x60;, shows that the message has not been read by the user. | [optional] 
**conversation** | **str** | The cleaned message body. If &#x60;html_as_markdown&#x60; is &#x60;true&#x60;, the text is Markdown-formatted. Otherwise, Nylas returns plain text. For Agent Accounts, Nylas returns the Markdown-formatted text in &#x60;email_as_markdown&#x60;. | [optional] 
**email_as_markdown** | **str** | (Agent Accounts only) The cleaned message body, formatted as Markdown. Nylas returns this field when &#x60;html_as_markdown&#x60; is &#x60;true&#x60;. | [optional] 

## Example

```python
from nylas_python_sdk.models.inline_object33_data_inner import InlineObject33DataInner

# TODO update the JSON string below
json = "{}"
# create an instance of InlineObject33DataInner from a JSON string
inline_object33_data_inner_instance = InlineObject33DataInner.from_json(json)
# print the JSON string representation of the object
print(InlineObject33DataInner.to_json())

# convert the object into a dict
inline_object33_data_inner_dict = inline_object33_data_inner_instance.to_dict()
# create an instance of InlineObject33DataInner from a dict
inline_object33_data_inner_from_dict = InlineObject33DataInner.from_dict(inline_object33_data_inner_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


