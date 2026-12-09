# SendMessageRequestReplyToInner


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**name** | **str** | The name of the person who should receive replies to the message. | [optional] 
**email** | **str** | The email address of the person who should receive replies to the message. | [optional] 

## Example

```python
from nylas_python_sdk.models.send_message_request_reply_to_inner import SendMessageRequestReplyToInner

# TODO update the JSON string below
json = "{}"
# create an instance of SendMessageRequestReplyToInner from a JSON string
send_message_request_reply_to_inner_instance = SendMessageRequestReplyToInner.from_json(json)
# print the JSON string representation of the object
print(SendMessageRequestReplyToInner.to_json())

# convert the object into a dict
send_message_request_reply_to_inner_dict = send_message_request_reply_to_inner_instance.to_dict()
# create an instance of SendMessageRequestReplyToInner from a dict
send_message_request_reply_to_inner_from_dict = SendMessageRequestReplyToInner.from_dict(send_message_request_reply_to_inner_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


