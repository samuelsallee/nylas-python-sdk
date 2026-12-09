# OnJoinMessage

A message the Notetaker bot posts to the meeting chat shortly after joining.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**type** | **str** | The message format. Currently only &#x60;text&#x60; is supported. Plain-text content is preferred; any HTML tags in &#x60;content&#x60; are stripped before the message is sent. | 
**content** | **str** | The message text the bot posts to the meeting chat. After HTML tags are stripped, the remaining text must be at least 1 character. Requests whose &#x60;content&#x60; becomes empty after sanitization are rejected with a validation error. | 
**send_after_ms** | **int** | Delay in milliseconds between the moment the bot joins the meeting and the moment this message is posted. Each &#x60;on_join&#x60; message is scheduled independently against its own delay; messages are posted in the order their delays expire. | 

## Example

```python
from nylas_python_sdk.models.on_join_message import OnJoinMessage

# TODO update the JSON string below
json = "{}"
# create an instance of OnJoinMessage from a JSON string
on_join_message_instance = OnJoinMessage.from_json(json)
# print the JSON string representation of the object
print(OnJoinMessage.to_json())

# convert the object into a dict
on_join_message_dict = on_join_message_instance.to_dict()
# create an instance of OnJoinMessage from a dict
on_join_message_from_dict = OnJoinMessage.from_dict(on_join_message_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


