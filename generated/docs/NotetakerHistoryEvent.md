# NotetakerHistoryEvent

A history event that records a change to a Notetaker bot.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**created_at** | **int** | When this history event was recorded, in seconds using the Unix timestamp format. | [optional] 
**event_type** | **str** | The type of history event. | [optional] 
**data** | [**NotetakerHistoryEventData**](NotetakerHistoryEventData.md) |  | [optional] 

## Example

```python
from nylas_python_sdk.models.notetaker_history_event import NotetakerHistoryEvent

# TODO update the JSON string below
json = "{}"
# create an instance of NotetakerHistoryEvent from a JSON string
notetaker_history_event_instance = NotetakerHistoryEvent.from_json(json)
# print the JSON string representation of the object
print(NotetakerHistoryEvent.to_json())

# convert the object into a dict
notetaker_history_event_dict = notetaker_history_event_instance.to_dict()
# create an instance of NotetakerHistoryEvent from a dict
notetaker_history_event_from_dict = NotetakerHistoryEvent.from_dict(notetaker_history_event_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


