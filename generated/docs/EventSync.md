# EventSync


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**id** | **str** | The Notetaker bot ID. Read-only; returned in responses but not required in create or update requests. | [optional] [readonly] 
**meeting_settings** | [**MeetingSettings**](MeetingSettings.md) |  | [optional] 
**name** | **str** | The display name for the Notetaker bot. | [optional] [default to 'Nylas Notetaker']

## Example

```python
from nylas_python_sdk.models.event_sync import EventSync

# TODO update the JSON string below
json = "{}"
# create an instance of EventSync from a JSON string
event_sync_instance = EventSync.from_json(json)
# print the JSON string representation of the object
print(EventSync.to_json())

# convert the object into a dict
event_sync_dict = event_sync_instance.to_dict()
# create an instance of EventSync from a dict
event_sync_from_dict = EventSync.from_dict(event_sync_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


