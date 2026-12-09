# SendMessageRequest


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**attachments** | [**List[SendMessageRequestAttachmentsInner]**](SendMessageRequestAttachmentsInner.md) | An array of files to be sent with the message. | [optional] 
**bcc** | [**List[SendMessageRequestBccInner]**](SendMessageRequestBccInner.md) | A list of people BCC&#39;d on the message. | [optional] 
**body** | **str** | The HTML body of the message. | [optional] 
**cc** | [**List[SendMessageRequestCcInner]**](SendMessageRequestCcInner.md) | A list of people CC&#39;d on the message. | [optional] 
**custom_headers** | [**List[SendMessageRequestCustomHeadersInner]**](SendMessageRequestCustomHeadersInner.md) | An array of custom headers to add to the message. | [optional] 
**var_from** | [**List[SendMessageRequestFromInner]**](SendMessageRequestFromInner.md) | The sender of the message. Accepts a single object in an array. If omitted, Nylas uses the grant&#39;s email address and display name. | [optional] 
**is_plaintext** | **bool** | When &#x60;true&#x60;, the message body is sent as plain text and the MIME data doesn&#39;t include the HTML version of the message. When &#x60;false&#x60;, the message body is sent as HTML. | [optional] [default to False]
**metadata** | **Dict[str, str]** | The metadata associated with the object. For more information, see [Metadata](/docs/reference/api/#metadata). | [optional] 
**reply_to** | [**List[SendMessageRequestReplyToInner]**](SendMessageRequestReplyToInner.md) | A list of people who should receive replies to the message by default. | [optional] 
**reply_to_message_id** | **str** | The ID of the message you&#39;re replying to. For Gmail and Microsoft Graph, this is the message ID on the provider. For IMAP Send, this is the [RFC822](https://datatracker.ietf.org/doc/html/rfc822#section-4.6.1) &#x60;Message-ID&#x60; header of the message you&#39;re replying to. | [optional] 
**send_at** | **int** | The time when Nylas should send the message, in seconds using the Unix timestamp format. This time must be at least one minute in the future from the time you make your request. You can schedule a message to be sent up to 30 days in the future. If the request includes &#x60;tracking_options.domain_name&#x60;, Nylas validates the hostname when it creates the schedule and revalidates it before delivery. | [optional] 
**subject** | **str** | The subject of the message. | [optional] 
**template** | [**SendMessageRequestTemplate**](SendMessageRequestTemplate.md) |  | [optional] 
**to** | [**List[SendMessageRequestToInner]**](SendMessageRequestToInner.md) | A list of people that the message will be sent to. A message must have at least one recipient in &#x60;to&#x60;, &#x60;cc&#x60;, or &#x60;bcc&#x60;. | [optional] 
**tracking_options** | [**SendMessageRequestTrackingOptions**](SendMessageRequestTrackingOptions.md) |  | [optional] 
**use_draft** | **bool** | (Google and Microsoft only) When &#x60;true&#x60;, Nylas saves the message in the user&#39;s Drafts folder until its &#x60;send_at&#x60; time. This field can&#39;t be &#x60;true&#x60; if &#x60;send_at&#x60; is undefined. | [optional] [default to False]
**signature_id** | **str** | The ID of a [signature](/docs/v3/email/signatures/) to append to the message body. Nylas inserts the signature after a line break at the end of the body, including after any quoted text in replies and forwards. Only one signature can be used per message. | [optional] 

## Example

```python
from nylas_python_sdk.models.send_message_request import SendMessageRequest

# TODO update the JSON string below
json = "{}"
# create an instance of SendMessageRequest from a JSON string
send_message_request_instance = SendMessageRequest.from_json(json)
# print the JSON string representation of the object
print(SendMessageRequest.to_json())

# convert the object into a dict
send_message_request_dict = send_message_request_instance.to_dict()
# create an instance of SendMessageRequest from a dict
send_message_request_from_dict = SendMessageRequest.from_dict(send_message_request_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


