# Messages

Custom announcements the Notetaker bot posts to the meeting chat. Use this to greet attendees when the bot joins, or to acknowledge new participants as they arrive. Messages are optional; when omitted, the bot only posts the default recording-and-transcription notice described in [Using Nylas Notetaker](/docs/v3/notetaker/).  Like other `notetaker_settings` fields, `messages` participates in the configuration hierarchy and uses whole-object override semantics: the most specific layer that sets `messages` completely replaces the parent's value (there is no per-message merging). See [Custom announcements](/docs/v3/notetaker/custom-announcements/) for the full inheritance model.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**on_join** | [**List[OnJoinMessage]**](OnJoinMessage.md) | Messages the bot sends shortly after it joins the meeting. Each message has its own configurable delay measured from the moment the bot joins. Up to 10 messages per trigger. Responses return &#x60;null&#x60; when &#x60;messages&#x60; is set without this trigger. | [optional] 
**on_participant_join** | [**List[OnParticipantJoinMessage]**](OnParticipantJoinMessage.md) | Messages the bot sends when a new participant joins the meeting. Each message uses a trailing debounce window — if another participant joins before the window expires, the timer resets and only one message is posted per burst of joins. Up to 10 messages per trigger. Responses return &#x60;null&#x60; when &#x60;messages&#x60; is set without this trigger. | [optional] 

## Example

```python
from nylas_python_sdk.models.messages import Messages

# TODO update the JSON string below
json = "{}"
# create an instance of Messages from a JSON string
messages_instance = Messages.from_json(json)
# print the JSON string representation of the object
print(Messages.to_json())

# convert the object into a dict
messages_dict = messages_instance.to_dict()
# create an instance of Messages from a dict
messages_from_dict = Messages.from_dict(messages_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


