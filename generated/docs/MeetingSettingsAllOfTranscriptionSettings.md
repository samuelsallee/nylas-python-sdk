# MeetingSettingsAllOfTranscriptionSettings

Optional settings that tune how Notetaker transcribes audio. `transcription` must be `true` for these settings to take effect. Provide any combination of the fields below.  The fields fall into two independent groups:  - **Language hints** (`expected_languages`, `fallback_language`) constrain automatic   language detection. This declares the languages you expect; it does not translate   transcripts or force the recording into a specific language. - **Keyword hints** (`keywords`, `use_speaker_names_as_keywords`) bias recognition toward   domain-specific terms such as names, acronyms, and product names.  Set on individual Notetakers, on calendar sync, or on event sync. When set on a calendar, events inherit the value unless the event's own request overrides it. Send `null` or `{}` to clear inherited settings and return to default transcription behavior.  See [Set transcription languages](/docs/v3/notetaker/transcription-settings/) for supported language codes and validation rules.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**expected_languages** | **List[str]** | Language codes the audio is expected to contain. Optional. When provided, it must contain at least one supported code and cannot be &#x60;null&#x60; or empty. When omitted, transcription considers all supported languages. | [optional] 
**fallback_language** | **str** | Language to use if Notetaker does not detect one of the &#x60;expected_languages&#x60;. Optional. When &#x60;expected_languages&#x60; is set, the fallback must be one of those codes. When &#x60;expected_languages&#x60; is omitted, transcription considers all supported languages and the fallback may be any supported code. When &#x60;fallback_language&#x60; is omitted, the transcriber auto-detects the language. | [optional] 
**keywords** | **List[str]** | Domain-specific terms that bias transcription toward recognizing them correctly, such as names, acronyms, and product names. Optional. All terms together can contain up to 200 words, and each term can contain up to 6 words. Words are separated by spaces, so &#x60;Nylas&#x60; uses 1 word and &#x60;Jane Doe&#x60; uses 2. Each term must also be 1 to 200 characters and cannot contain control characters. Cannot be &#x60;null&#x60;. | [optional] 
**use_speaker_names_as_keywords** | **bool** | When &#x60;true&#x60;, Notetaker adds known speaker names to the keyword set so they are transcribed accurately. Optional. Cannot be &#x60;null&#x60;. | [optional] 

## Example

```python
from nylas_python_sdk.models.meeting_settings_all_of_transcription_settings import MeetingSettingsAllOfTranscriptionSettings

# TODO update the JSON string below
json = "{}"
# create an instance of MeetingSettingsAllOfTranscriptionSettings from a JSON string
meeting_settings_all_of_transcription_settings_instance = MeetingSettingsAllOfTranscriptionSettings.from_json(json)
# print the JSON string representation of the object
print(MeetingSettingsAllOfTranscriptionSettings.to_json())

# convert the object into a dict
meeting_settings_all_of_transcription_settings_dict = meeting_settings_all_of_transcription_settings_instance.to_dict()
# create an instance of MeetingSettingsAllOfTranscriptionSettings from a dict
meeting_settings_all_of_transcription_settings_from_dict = MeetingSettingsAllOfTranscriptionSettings.from_dict(meeting_settings_all_of_transcription_settings_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


