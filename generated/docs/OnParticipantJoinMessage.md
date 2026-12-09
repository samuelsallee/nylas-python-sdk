# OnParticipantJoinMessage

A message the Notetaker bot posts to the meeting chat when a new participant joins, using a trailing debounce window so a burst of joins only produces a single message.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**type** | **str** | The message format. Currently only &#x60;text&#x60; is supported. Plain-text content is preferred; any HTML tags in &#x60;content&#x60; are stripped before the message is sent. | 
**content** | **str** | The message text the bot posts to the meeting chat. After HTML tags are stripped, the remaining text must be at least 1 character. Requests whose &#x60;content&#x60; becomes empty after sanitization are rejected with a validation error. | 
**debounce_ms** | **int** | Trailing debounce window in milliseconds. When a participant joins, the bot waits this long before posting the message. If another participant joins inside the window, the timer resets — the message is only posted once the window expires without another join event. This collapses a burst of nearly-simultaneous joins into a single announcement. | 

## Example

```python
from nylas_python_sdk.models.on_participant_join_message import OnParticipantJoinMessage

# TODO update the JSON string below
json = "{}"
# create an instance of OnParticipantJoinMessage from a JSON string
on_participant_join_message_instance = OnParticipantJoinMessage.from_json(json)
# print the JSON string representation of the object
print(OnParticipantJoinMessage.to_json())

# convert the object into a dict
on_participant_join_message_dict = on_participant_join_message_instance.to_dict()
# create an instance of OnParticipantJoinMessage from a dict
on_participant_join_message_from_dict = OnParticipantJoinMessage.from_dict(on_participant_join_message_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


