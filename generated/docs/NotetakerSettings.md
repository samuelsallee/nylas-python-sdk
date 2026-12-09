# NotetakerSettings

Flat Notetaker settings for the configuration system. Omitted fields inherit from the parent configuration. After inheritance, dependency rules determine effective settings: summary and action_items require transcription. Nylas captures effective settings at dispatch; later parent edits do not rewrite an existing run's snapshot.  Cannot be used together with the legacy `name` and `meeting_settings` fields.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**name** | **str** | The display name shown when the Notetaker joins a meeting. | [optional] 
**recording_type** | **str** | What Notetaker records. &#x60;audio_video&#x60; produces an MP4 recording of the meeting&#39;s video and audio. &#x60;audio&#x60; produces an MP3 audio-only recording and does not capture video. Transcription, summaries, and action items work with either value. When no level of the configuration hierarchy sets it, Notetaker records audio and video. | [optional] 
**transcription** | **bool** | When &#x60;true&#x60;, Notetaker transcribes the meeting&#39;s audio. | [optional] 
**transcription_settings** | [**NotetakerSettingsTranscriptionSettings**](NotetakerSettingsTranscriptionSettings.md) |  | [optional] 
**summary** | **bool** | When &#x60;true&#x60;, Notetaker generates a summary of the meeting. Requires &#x60;transcription&#x60; to also be &#x60;true&#x60;. | [optional] 
**summary_settings** | [**NotetakerSettingsSummarySettings**](NotetakerSettingsSummarySettings.md) |  | [optional] 
**action_items** | **bool** | When &#x60;true&#x60;, Notetaker generates a list of action items. Requires &#x60;transcription&#x60; to also be &#x60;true&#x60;. | [optional] 
**action_items_settings** | [**NotetakerSettingsActionItemsSettings**](NotetakerSettingsActionItemsSettings.md) |  | [optional] 
**leave_after_silence_seconds** | **int** | Seconds of continuous silence after which the Notetaker automatically leaves the meeting. Must be between 10 and 3600 seconds (1 hour). | [optional] [default to 300]
**leave_detection_delay_seconds** | **int** | Seconds that the Notetaker waits after it joins the meeting before it can leave automatically because of silence or because no participants remain. Must be between 0 and 3600 seconds (1 hour). | [optional] [default to 0]
**messages** | [**Messages**](Messages.md) |  | [optional] 
**video_output** | [**VideoOutput**](VideoOutput.md) |  | [optional] 
**retention_time** | **int** | How long Notetaker media (recording, transcript, summary, action items, and thumbnail) is kept before Nylas automatically deletes it, in seconds. Must be between 300 and 2,592,000 seconds (5 minutes to 30 days). The clock starts when the media is first stored after the meeting ends. Defaults to 1,209,600 seconds (14 days). Nylas resolves the effective value from the configuration hierarchy each time it checks for expiration, so changing it on an application or workspace configuration also re-times existing media that inherits it. Setting it on a single Notetaker overrides the configuration for that bot, and can only be changed while the Notetaker is still scheduled. | [optional] [default to 1209600]

## Example

```python
from nylas_python_sdk.models.notetaker_settings import NotetakerSettings

# TODO update the JSON string below
json = "{}"
# create an instance of NotetakerSettings from a JSON string
notetaker_settings_instance = NotetakerSettings.from_json(json)
# print the JSON string representation of the object
print(NotetakerSettings.to_json())

# convert the object into a dict
notetaker_settings_dict = notetaker_settings_instance.to_dict()
# create an instance of NotetakerSettings from a dict
notetaker_settings_from_dict = NotetakerSettings.from_dict(notetaker_settings_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


