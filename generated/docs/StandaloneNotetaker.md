# StandaloneNotetaker


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**id** | **str** | The Notetaker ID. | [optional] 
**join_time** | **int** | When Notetaker joined the meeting, in seconds using the Unix timestamp format. | [optional] 
**meeting_link** | **str** | The meeting link. | [optional] 
**meeting_provider** | **str** | The meeting provider. | [optional] 
**notetaker_settings** | [**NotetakerSettings**](NotetakerSettings.md) | The Notetaker&#39;s settings. Returned for Notetakers created or updated with &#x60;notetaker_settings&#x60;. For these Notetakers, the response doesn&#39;t include &#x60;name&#x60; or &#x60;meeting_settings&#x60;. | [optional] 
**meeting_settings** | [**MeetingSettings**](MeetingSettings.md) | Returned only for Notetakers created with the deprecated &#x60;name&#x60; and &#x60;meeting_settings&#x60; fields. | [optional] 
**name** | **str** | The display name for the Notetaker bot. Returned only for Notetakers created with the deprecated &#x60;name&#x60; and &#x60;meeting_settings&#x60; fields. | [optional] [default to 'Nylas Notetaker']
**state** | **str** | The current state of the Notetaker bot. For what each value means, see [Notetaker states and meeting states](/docs/v3/notetaker/states/). | [optional] 
**meeting_state** | **str** | Additional detail about the Notetaker&#39;s current &#x60;state&#x60;, such as why it left a meeting or couldn&#39;t join. Omitted when there is no additional detail. The value depends on &#x60;state&#x60;:  - &#x60;connecting&#x60;: &#x60;dispatched&#x60;, &#x60;waiting_for_entry&#x60; - &#x60;attending&#x60;: &#x60;recording_active&#x60; - &#x60;disconnected&#x60;: &#x60;meeting_ended&#x60;, &#x60;kicked&#x60;, &#x60;no_activity&#x60;, &#x60;no_participants&#x60;, &#x60;api_request&#x60;, &#x60;webinar_not_supported&#x60;, &#x60;cancelled&#x60;, &#x60;error&#x60; - &#x60;failed_entry&#x60;: &#x60;error&#x60;, &#x60;internal_error&#x60;, &#x60;bad_meeting_code&#x60;, &#x60;bad_meeting_link&#x60;, &#x60;invalid_token&#x60;, &#x60;meeting_passcode_required&#x60;, &#x60;meeting_email_required&#x60;, &#x60;meeting_registration_required&#x60;, &#x60;host_sign_in_required&#x60;, &#x60;host_meeting_in_progress&#x60;, &#x60;webinar_not_supported&#x60;, &#x60;entry_denied&#x60;, &#x60;no_response&#x60;, &#x60;meeting_capacity_reached&#x60;, &#x60;meeting_in_past&#x60;, &#x60;no_participants&#x60;, &#x60;cancelled&#x60;  For what each value means, see [Notetaker states and meeting states](/docs/v3/notetaker/states/). | [optional] 
**source** | **str** | How the Notetaker was created. Standalone Notetakers return &#x60;standalone&#x60;. | [optional] 
**created_at** | **int** | When the Notetaker was created, in seconds using the Unix timestamp format. | [optional] 
**config_resolution** | [**ConfigResolution**](ConfigResolution.md) |  | [optional] 

## Example

```python
from nylas_python_sdk.models.standalone_notetaker import StandaloneNotetaker

# TODO update the JSON string below
json = "{}"
# create an instance of StandaloneNotetaker from a JSON string
standalone_notetaker_instance = StandaloneNotetaker.from_json(json)
# print the JSON string representation of the object
print(StandaloneNotetaker.to_json())

# convert the object into a dict
standalone_notetaker_dict = standalone_notetaker_instance.to_dict()
# create an instance of StandaloneNotetaker from a dict
standalone_notetaker_from_dict = StandaloneNotetaker.from_dict(standalone_notetaker_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


