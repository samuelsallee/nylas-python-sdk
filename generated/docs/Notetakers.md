# Notetakers


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**join_time** | **int** | When the Notetaker bot should join the meeting, in seconds using the Unix timestamp format. If you don&#39;t specify a time, Notetaker joins the meeting immediately.  If you provide a time that&#39;s in the past, Nylas returns an error. | [optional] 
**meeting_link** | **str** | A meeting invitation link that Notetaker uses to join the meeting. | 
**config_id** | **str** | The ID of an existing configuration to use for this Notetaker. The Notetaker inherits all settings from this configuration and its parent chain. Cannot be used together with &#x60;notetaker_settings&#x60;. | [optional] 
**notetaker_settings** | [**NotetakerSettings**](NotetakerSettings.md) |  | [optional] 
**meeting_settings** | [**MeetingSettings**](MeetingSettings.md) | **Deprecated.** Use &#x60;notetaker_settings&#x60; instead. Cannot be used together with &#x60;notetaker_settings&#x60; or &#x60;config_id&#x60;. | [optional] 
**name** | **str** | **Deprecated.** Use &#x60;notetaker_settings.name&#x60; instead. Cannot be used together with &#x60;notetaker_settings&#x60; or &#x60;config_id&#x60;. | [optional] [default to 'Nylas Notetaker']

## Example

```python
from nylas_python_sdk.models.notetakers import Notetakers

# TODO update the JSON string below
json = "{}"
# create an instance of Notetakers from a JSON string
notetakers_instance = Notetakers.from_json(json)
# print the JSON string representation of the object
print(Notetakers.to_json())

# convert the object into a dict
notetakers_dict = notetakers_instance.to_dict()
# create an instance of Notetakers from a dict
notetakers_from_dict = Notetakers.from_dict(notetakers_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


