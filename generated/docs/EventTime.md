# EventTime

A specific point in time (for example, the start time of an event).

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**time** | **int** | The time that the meeting occurs, in seconds using the Unix timestamp format. | [optional] 
**timezone** | **str** | The timezone of the event as an [IANA-formatted](https://en.wikipedia.org/wiki/List_of_tz_database_time_zones) string. If populated, Nylas reads the value of &#x60;time&#x60; with the provided timezone. | [optional] 

## Example

```python
from nylas_python_sdk.models.event_time import EventTime

# TODO update the JSON string below
json = "{}"
# create an instance of EventTime from a JSON string
event_time_instance = EventTime.from_json(json)
# print the JSON string representation of the object
print(EventTime.to_json())

# convert the object into a dict
event_time_dict = event_time_instance.to_dict()
# create an instance of EventTime from a dict
event_time_from_dict = EventTime.from_dict(event_time_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


