# UpdateNotetakerRequest


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**join_time** | **int** | When Notetaker should join the meeting, in seconds using the Unix timestamp format. If empty, Notetaker joins the meeting immediately.  If you provide a time that&#39;s in the past, Nylas returns an error. | [optional] 
**meeting_link** | **str** | A new meeting link for the Notetaker to join. Must be a Google Meet, Zoom, or Microsoft Teams meeting link. Updating the link also updates the Notetaker&#39;s &#x60;meeting_provider&#x60;. | [optional] 
**notetaker_settings** | [**NotetakerSettings**](NotetakerSettings.md) |  | [optional] 
**meeting_settings** | [**MeetingSettings**](MeetingSettings.md) | **Deprecated.** Use &#x60;notetaker_settings&#x60; instead. Cannot be used together with &#x60;notetaker_settings&#x60;. | [optional] 
**name** | **str** | **Deprecated.** Use &#x60;notetaker_settings.name&#x60; instead. Cannot be used together with &#x60;notetaker_settings&#x60;. | [optional] [default to 'Nylas Notetaker']

## Example

```python
from nylas_python_sdk.models.update_notetaker_request import UpdateNotetakerRequest

# TODO update the JSON string below
json = "{}"
# create an instance of UpdateNotetakerRequest from a JSON string
update_notetaker_request_instance = UpdateNotetakerRequest.from_json(json)
# print the JSON string representation of the object
print(UpdateNotetakerRequest.to_json())

# convert the object into a dict
update_notetaker_request_dict = update_notetaker_request_instance.to_dict()
# create an instance of UpdateNotetakerRequest from a dict
update_notetaker_request_from_dict = UpdateNotetakerRequest.from_dict(update_notetaker_request_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


