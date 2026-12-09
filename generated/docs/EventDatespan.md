# EventDatespan

A span of days, without specific clock-based start and end times (for example, a business quarter or semester). For more information, see [All-day event handling](/docs/v3/calendar/using-the-events-api/#all-day-event-handling).

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**start_date** | **str** | The event&#39;s start date, in [ISO 8601 format](https://en.wikipedia.org/wiki/ISO_8601#Calendar_dates). | [optional] 
**end_date** | **str** | The event&#39;s end date (inclusive), in [ISO 8601 format](https://en.wikipedia.org/wiki/ISO_8601#Calendar_dates). | [optional] 

## Example

```python
from nylas_python_sdk.models.event_datespan import EventDatespan

# TODO update the JSON string below
json = "{}"
# create an instance of EventDatespan from a JSON string
event_datespan_instance = EventDatespan.from_json(json)
# print the JSON string representation of the object
print(EventDatespan.to_json())

# convert the object into a dict
event_datespan_dict = event_datespan_instance.to_dict()
# create an instance of EventDatespan from a dict
event_datespan_from_dict = EventDatespan.from_dict(event_datespan_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


