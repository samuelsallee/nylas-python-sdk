# SendMessageMessage

The message.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**message_id** | **str** | The ID of the message. | [optional] 
**thread_id** | **str** | The Agent Account thread the message belongs to. Empty for a transactional send. | [optional] 
**grant_id** | **str** | The Agent Account grant that sent the message. Empty for a transactional send. | [optional] 
**application_id** | **str** | The ID of your Nylas application. | [optional] 
**var_from** | **str** | The email address the message was sent from. | [optional] 
**sending_domain** | **str** | The domain the message was sent from. | [optional] 
**subject** | **str** | The message subject. | [optional] 
**sent_at** | **int** | When Nylas accepted the message, as a Unix timestamp in seconds. | [optional] 
**last_event_at** | **int** | When the most recent event for any recipient happened, as a Unix timestamp in seconds. | [optional] 

## Example

```python
from nylas_python_sdk.models.send_message_message import SendMessageMessage

# TODO update the JSON string below
json = "{}"
# create an instance of SendMessageMessage from a JSON string
send_message_message_instance = SendMessageMessage.from_json(json)
# print the JSON string representation of the object
print(SendMessageMessage.to_json())

# convert the object into a dict
send_message_message_dict = send_message_message_instance.to_dict()
# create an instance of SendMessageMessage from a dict
send_message_message_from_dict = SendMessageMessage.from_dict(send_message_message_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


