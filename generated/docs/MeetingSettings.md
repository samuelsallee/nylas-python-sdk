# MeetingSettings


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**action_items** | **bool** | When &#x60;true&#x60;, Notetaker generates a list of action items from the meeting. If &#x60;action_items&#x60; is &#x60;true&#x60;, &#x60;video_recording&#x60;, &#x60;audio_recording&#x60;, and &#x60;transcription&#x60; must also be &#x60;true&#x60;. | [optional] [default to False]
**action_items_settings** | [**MeetingSettingsCommonActionItemsSettings**](MeetingSettingsCommonActionItemsSettings.md) |  | [optional] 
**audio_recording** | **bool** | When &#x60;true&#x60;, Notetaker records the meeting&#39;s audio. | [optional] [default to True]
**leave_after_silence_seconds** | **int** | The number of seconds of silence after which the Notetaker bot automatically leaves the meeting. This helps end recordings when meetings have concluded but participants haven&#39;t disconnected the call. Must be between 10 and 3600 seconds (1 hour). | [optional] [default to 300]
**summary** | **bool** | When &#x60;true&#x60;, Notetaker generates a summary of the meeting. If &#x60;summary&#x60; is &#x60;true&#x60;, &#x60;video_recording&#x60;, &#x60;audio_recording&#x60;, and &#x60;transcription&#x60; must also be &#x60;true&#x60;. | [optional] [default to False]
**summary_settings** | [**MeetingSettingsCommonSummarySettings**](MeetingSettingsCommonSummarySettings.md) |  | [optional] 
**transcription** | **bool** | When &#x60;true&#x60;, Notetaker transcribes the meeting&#39;s audio. If &#x60;transcription&#x60; is &#x60;true&#x60;, &#x60;video_recording&#x60; and &#x60;audio_recording&#x60; must also be &#x60;true&#x60;. | [optional] [default to True]
**video_recording** | **bool** | When &#x60;true&#x60;, Notetaker records the meeting&#39;s video. | [optional] [default to True]
**transcription_settings** | [**MeetingSettingsAllOfTranscriptionSettings**](MeetingSettingsAllOfTranscriptionSettings.md) |  | [optional] 
**messages** | [**Messages**](Messages.md) |  | [optional] 

## Example

```python
from nylas_python_sdk.models.meeting_settings import MeetingSettings

# TODO update the JSON string below
json = "{}"
# create an instance of MeetingSettings from a JSON string
meeting_settings_instance = MeetingSettings.from_json(json)
# print the JSON string representation of the object
print(MeetingSettings.to_json())

# convert the object into a dict
meeting_settings_dict = meeting_settings_instance.to_dict()
# create an instance of MeetingSettings from a dict
meeting_settings_from_dict = MeetingSettings.from_dict(meeting_settings_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


