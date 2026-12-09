# StandaloneNotetakerHistoryEventData

The Notetaker bot payload at the time of the event.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**id** | **str** | The Notetaker ID. | [optional] 
**join_time** | **int** | When Notetaker joins the meeting, in seconds using the Unix timestamp format. | [optional] 
**meeting_link** | **str** | The meeting link. | [optional] 
**meeting_provider** | **str** | The meeting provider. | [optional] 
**meeting_settings** | [**MeetingSettings**](MeetingSettings.md) | The Notetaker&#39;s meeting settings. When the request that created or updated the Notetaker includes any Notetaker settings, &#x60;notetaker.created&#x60; and &#x60;notetaker.updated&#x60; events show only the values sent in that request, and the recording, transcription, summary, and action item settings that weren&#39;t sent appear as &#x60;false&#x60;. To get the settings in effect, return the Notetaker. | [optional] 
**object** | **str** | The type of object. | [optional] 
**state** | **str** | The state of the Notetaker bot at the time of the event. History events use &#x60;processing&#x60;, &#x60;available&#x60;, and &#x60;none&#x60; where the Notetaker object uses &#x60;media_processing&#x60;, &#x60;media_available&#x60;, and &#x60;no_media&#x60;. For what each value means, see [Notetaker states and meeting states](/docs/v3/notetaker/states/). | [optional] 
**status** | **str** | The status of the Notetaker bot at the time of the event. This is the same value as &#x60;state&#x60;. | [optional] 
**meeting_state** | **str** | Additional detail about the Notetaker&#39;s &#x60;state&#x60; for &#x60;notetaker.meeting_state&#x60; events. The value depends on &#x60;state&#x60;:  - &#x60;connecting&#x60;: &#x60;dispatched&#x60;, &#x60;waiting_for_entry&#x60; - &#x60;attending&#x60;: &#x60;recording_active&#x60; - &#x60;disconnected&#x60;: &#x60;meeting_ended&#x60;, &#x60;kicked&#x60;, &#x60;no_activity&#x60;, &#x60;no_participants&#x60;, &#x60;api_request&#x60;, &#x60;webinar_not_supported&#x60;, &#x60;cancelled&#x60;, &#x60;error&#x60; - &#x60;failed_entry&#x60;: &#x60;error&#x60;, &#x60;internal_error&#x60;, &#x60;bad_meeting_code&#x60;, &#x60;bad_meeting_link&#x60;, &#x60;invalid_token&#x60;, &#x60;meeting_passcode_required&#x60;, &#x60;meeting_email_required&#x60;, &#x60;meeting_registration_required&#x60;, &#x60;host_sign_in_required&#x60;, &#x60;host_meeting_in_progress&#x60;, &#x60;webinar_not_supported&#x60;, &#x60;entry_denied&#x60;, &#x60;no_response&#x60;, &#x60;meeting_capacity_reached&#x60;, &#x60;meeting_in_past&#x60;, &#x60;no_participants&#x60;, &#x60;cancelled&#x60;  For what each value means, see [Notetaker states and meeting states](/docs/v3/notetaker/states/). | [optional] 
**media** | [**NotetakerHistoryEventDataMedia**](NotetakerHistoryEventDataMedia.md) |  | [optional] 
**event** | [**NotetakerHistoryEventDataEvent**](NotetakerHistoryEventDataEvent.md) |  | [optional] 

## Example

```python
from nylas_python_sdk.models.standalone_notetaker_history_event_data import StandaloneNotetakerHistoryEventData

# TODO update the JSON string below
json = "{}"
# create an instance of StandaloneNotetakerHistoryEventData from a JSON string
standalone_notetaker_history_event_data_instance = StandaloneNotetakerHistoryEventData.from_json(json)
# print the JSON string representation of the object
print(StandaloneNotetakerHistoryEventData.to_json())

# convert the object into a dict
standalone_notetaker_history_event_data_dict = standalone_notetaker_history_event_data_instance.to_dict()
# create an instance of StandaloneNotetakerHistoryEventData from a dict
standalone_notetaker_history_event_data_from_dict = StandaloneNotetakerHistoryEventData.from_dict(standalone_notetaker_history_event_data_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


