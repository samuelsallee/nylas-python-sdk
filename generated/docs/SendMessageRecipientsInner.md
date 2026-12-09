# SendMessageRecipientsInner


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**recipient** | **str** | The recipient&#39;s email address. | [optional] 
**recipient_domain** | **str** | The recipient&#39;s domain. | [optional] 
**current_status** | **str** | The recipient&#39;s latest status. | [optional] 
**bounce_class** | **str** | When &#x60;current_status&#x60; is &#x60;bounced&#x60;, whether the bounce is permanent, temporary, or unclassified. | [optional] 
**events** | [**List[SendMessageRecipientsInnerEventsInner]**](SendMessageRecipientsInnerEventsInner.md) | Everything that happened for this recipient, oldest first. | [optional] 

## Example

```python
from nylas_python_sdk.models.send_message_recipients_inner import SendMessageRecipientsInner

# TODO update the JSON string below
json = "{}"
# create an instance of SendMessageRecipientsInner from a JSON string
send_message_recipients_inner_instance = SendMessageRecipientsInner.from_json(json)
# print the JSON string representation of the object
print(SendMessageRecipientsInner.to_json())

# convert the object into a dict
send_message_recipients_inner_dict = send_message_recipients_inner_instance.to_dict()
# create an instance of SendMessageRecipientsInner from a dict
send_message_recipients_inner_from_dict = SendMessageRecipientsInner.from_dict(send_message_recipients_inner_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


