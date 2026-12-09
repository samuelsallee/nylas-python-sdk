# StandaloneNotetakerHistoryEvent

A history event that records a change to a Notetaker bot.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**created_at** | **int** | When this history event was recorded, in seconds using the Unix timestamp format. | [optional] 
**event_type** | **str** | The type of history event. | [optional] 
**data** | [**StandaloneNotetakerHistoryEventData**](StandaloneNotetakerHistoryEventData.md) |  | [optional] 

## Example

```python
from nylas_python_sdk.models.standalone_notetaker_history_event import StandaloneNotetakerHistoryEvent

# TODO update the JSON string below
json = "{}"
# create an instance of StandaloneNotetakerHistoryEvent from a JSON string
standalone_notetaker_history_event_instance = StandaloneNotetakerHistoryEvent.from_json(json)
# print the JSON string representation of the object
print(StandaloneNotetakerHistoryEvent.to_json())

# convert the object into a dict
standalone_notetaker_history_event_dict = standalone_notetaker_history_event_instance.to_dict()
# create an instance of StandaloneNotetakerHistoryEvent from a dict
standalone_notetaker_history_event_from_dict = StandaloneNotetakerHistoryEvent.from_dict(standalone_notetaker_history_event_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


