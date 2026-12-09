# TransactionalSendMessage


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**id** | **str** | The message ID, in Message-ID header format. | [optional] 
**var_date** | **int** | When Nylas sent the message, in seconds using the Unix timestamp format. | [optional] 
**request_id** | **str** | The ID of the request. This is the same value as the top-level &#x60;request_id&#x60;. | [optional] 
**attachments** | [**List[AttachmentTransactionalSend]**](AttachmentTransactionalSend.md) | An array of Attachment objects. For google, linked Google Drive files are not included. For Microsoft, linked One Drive files are not included. | [optional] 
**bcc** | [**List[MessageParticipant]**](MessageParticipant.md) | An array of name/email address pairs that the message was BCC&#39;d to. For received messages, this is nearly always empty. | [optional] 
**body** | **str** | The body of the message. This field is the same as the &#x60;body&#x60; field in your request. | [optional] 
**cc** | [**List[MessageParticipant]**](MessageParticipant.md) | An array of name/email address pairs that the message was CC&#39;d to. | [optional] 
**custom_headers** | [**List[SendMessageRequestCustomHeadersInner]**](SendMessageRequestCustomHeadersInner.md) | The custom headers from your request. Returned when the request includes &#x60;custom_headers&#x60;. | [optional] 
**var_from** | [**List[MessageParticipantResponse]**](MessageParticipantResponse.md) | A list of name/email address pairs that the message was sent from. For transactional send, this will always be one pair. | [optional] 
**is_plaintext** | **bool** | Returned as &#x60;true&#x60; when the request sets &#x60;is_plaintext&#x60; to &#x60;true&#x60;. | [optional] 
**metadata** | **Dict[str, str]** | The metadata associated with the object. For more information, see [Metadata](/docs/reference/api/#metadata). | [optional] 
**object** | **str** | The object type of the response (in this case, &#x60;message&#x60;). | [optional] 
**reply_to** | [**List[MessageParticipant]**](MessageParticipant.md) | An array of name/email address pairs that should receive replies to the message. | [optional] 
**reply_to_message_id** | **str** | The &#x60;reply_to_message_id&#x60; from your request. Returned when the request includes it. | [optional] 
**schedule_id** | **str** | The ID of the scheduled send. Returned when the request includes &#x60;send_at&#x60;. | [optional] 
**send_at** | **int** | The time when Nylas sends the message, in seconds using the Unix timestamp format. Returned when the request includes &#x60;send_at&#x60;. | [optional] 
**snippet** | **str** | A short snippet (the first 100 characters, with HTML tags removed) of the message body. This is useful for displaying a preview of the message. | [optional] 
**subject** | **str** | The subject of the message. | [optional] 
**template** | [**TransactionalSendMessageTemplate**](TransactionalSendMessageTemplate.md) |  | [optional] 
**tracking_options** | [**TransactionalSendMessageTrackingOptions**](TransactionalSendMessageTrackingOptions.md) |  | [optional] 
**to** | [**List[MessageParticipant]**](MessageParticipant.md) | An array of name/email address pairs that the message was sent to. | [optional] 

## Example

```python
from nylas_python_sdk.models.transactional_send_message import TransactionalSendMessage

# TODO update the JSON string below
json = "{}"
# create an instance of TransactionalSendMessage from a JSON string
transactional_send_message_instance = TransactionalSendMessage.from_json(json)
# print the JSON string representation of the object
print(TransactionalSendMessage.to_json())

# convert the object into a dict
transactional_send_message_dict = transactional_send_message_instance.to_dict()
# create an instance of TransactionalSendMessage from a dict
transactional_send_message_from_dict = TransactionalSendMessage.from_dict(transactional_send_message_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


