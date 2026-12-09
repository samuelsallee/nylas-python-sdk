# SendTransactionalEmailRequest


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**attachments** | [**List[SendMessageRequestAttachmentsInner]**](SendMessageRequestAttachmentsInner.md) | An array of files to be sent with the message. | [optional] 
**bcc** | [**List[SendTransactionalEmailRequestBccInner]**](SendTransactionalEmailRequestBccInner.md) | A list of people to be BCC&#39;d on the message. | [optional] 
**body** | **str** | The HTML-formatted body of the message. | [optional] 
**cc** | [**List[SendTransactionalEmailRequestBccInner]**](SendTransactionalEmailRequestBccInner.md) | A list of people to be CC&#39;d on the message. | [optional] 
**custom_headers** | [**List[SendMessageRequestCustomHeadersInner]**](SendMessageRequestCustomHeadersInner.md) | An array of custom headers to add to the message. | [optional] 
**var_from** | [**SendTransactionalEmailRequestFrom**](SendTransactionalEmailRequestFrom.md) |  | 
**is_plaintext** | **bool** | When &#x60;true&#x60;, Nylas sends the message body as plain text and the MIME data doesn&#39;t include an HTML version of the message. When &#x60;false&#x60;, Nylas sends the message body as HTML. | [optional] [default to False]
**metadata** | **Dict[str, str]** | The metadata associated with the object. For more information, see [Metadata](/docs/reference/api/#metadata). | [optional] 
**reply_to** | [**List[SendMessageRequestReplyToInner]**](SendMessageRequestReplyToInner.md) | A list of people who should receive replies to the message by default. | [optional] 
**reply_to_message_id** | **str** | The ID of the message you are replying to. If you are using a message that was sent using Nylas&#39; Transactional Send, you may use the ID that was returned in the Nylas response. For all other messages, this is the [RFC822](https://datatracker.ietf.org/doc/html/rfc822#section-4.6.1) &#x60;Message-ID&#x60; header of the message you&#39;re replying to. | [optional] 
**send_at** | **int** | The time when Nylas should send the message, in seconds using the Unix timestamp format. Must be at least one minute in the future from the time you make your request. You can schedule a message to be sent up to 30 days in the future. If the request includes &#x60;tracking_options.domain_name&#x60;, Nylas validates the hostname when it creates the schedule and revalidates it before delivery. | [optional] 
**subject** | **str** | The subject line of the message. | [optional] 
**template** | [**SendTransactionalEmailRequestTemplate**](SendTransactionalEmailRequestTemplate.md) |  | [optional] 
**to** | [**List[SendTransactionalEmailRequestBccInner]**](SendTransactionalEmailRequestBccInner.md) | A list of recipients for the message. The request must include at least one recipient in &#x60;to&#x60;, &#x60;cc&#x60;, or &#x60;bcc&#x60;. | [optional] 
**tracking_options** | [**SendTransactionalEmailRequestTrackingOptions**](SendTransactionalEmailRequestTrackingOptions.md) |  | [optional] 

## Example

```python
from nylas_python_sdk.models.send_transactional_email_request import SendTransactionalEmailRequest

# TODO update the JSON string below
json = "{}"
# create an instance of SendTransactionalEmailRequest from a JSON string
send_transactional_email_request_instance = SendTransactionalEmailRequest.from_json(json)
# print the JSON string representation of the object
print(SendTransactionalEmailRequest.to_json())

# convert the object into a dict
send_transactional_email_request_dict = send_transactional_email_request_instance.to_dict()
# create an instance of SendTransactionalEmailRequest from a dict
send_transactional_email_request_from_dict = SendTransactionalEmailRequest.from_dict(send_transactional_email_request_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


