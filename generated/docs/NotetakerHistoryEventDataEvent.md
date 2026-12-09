# NotetakerHistoryEventDataEvent

Information about the calendar event associated with this Notetaker bot, if applicable.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**event_id** | **str** | The associated Nylas event ID. | [optional] 
**ical_uid** | **str** | The iCalendar UID of the event. | [optional] 
**master_event_id** | **str** | The master event ID for recurring events, if applicable. | [optional] 

## Example

```python
from nylas_python_sdk.models.notetaker_history_event_data_event import NotetakerHistoryEventDataEvent

# TODO update the JSON string below
json = "{}"
# create an instance of NotetakerHistoryEventDataEvent from a JSON string
notetaker_history_event_data_event_instance = NotetakerHistoryEventDataEvent.from_json(json)
# print the JSON string representation of the object
print(NotetakerHistoryEventDataEvent.to_json())

# convert the object into a dict
notetaker_history_event_data_event_dict = notetaker_history_event_data_event_instance.to_dict()
# create an instance of NotetakerHistoryEventDataEvent from a dict
notetaker_history_event_data_event_from_dict = NotetakerHistoryEventDataEvent.from_dict(notetaker_history_event_data_event_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


