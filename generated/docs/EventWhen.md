# EventWhen

An object that represents the time and duration of an event.  You can format `when` as one of four sub-objects: `time`, `timespan`, `date`, or `datespan`. These sub-objects allow you to capture and represent specific points in time.  `time` and `timespan` objects include optional timezone support.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**time** | **int** | The time that the meeting occurs, in seconds using the Unix timestamp format. | [optional] 
**timezone** | **str** | The timezone of the event as an [IANA-formatted](https://en.wikipedia.org/wiki/List_of_tz_database_time_zones) string. If populated, Nylas reads the value of &#x60;time&#x60; with the provided timezone. | [optional] 
**start_time** | **int** | The event&#39;s start time, in seconds using the Unix timestamp format. | [optional] 
**end_time** | **int** | The event&#39;s end time, in seconds using the Unix timestamp format. | [optional] 
**start_timezone** | **str** | The timezone of the event&#39;s &#x60;start_time&#x60; as an [IANA-formatted](https://en.wikipedia.org/wiki/List_of_tz_database_time_zones) string.  If you define &#x60;start_timezone&#x60; in your request, you must also define &#x60;end_timezone&#x60;. | [optional] 
**end_timezone** | **str** | The timezone of the event&#39;s &#x60;end_time&#x60; as an [IANA-formatted](https://en.wikipedia.org/wiki/List_of_tz_database_time_zones) string.  If you define &#x60;end_timezone&#x60; in your request, you must also define &#x60;start_timezone&#x60;. | [optional] 
**var_date** | **str** | The date of the event, in [ISO 8601 format](https://en.wikipedia.org/wiki/ISO_8601#Calendar_dates). | [optional] 
**start_date** | **str** | The event&#39;s start date, in [ISO 8601 format](https://en.wikipedia.org/wiki/ISO_8601#Calendar_dates). | [optional] 
**end_date** | **str** | The event&#39;s end date (inclusive), in [ISO 8601 format](https://en.wikipedia.org/wiki/ISO_8601#Calendar_dates). | [optional] 

## Example

```python
from nylas_python_sdk.models.event_when import EventWhen

# TODO update the JSON string below
json = "{}"
# create an instance of EventWhen from a JSON string
event_when_instance = EventWhen.from_json(json)
# print the JSON string representation of the object
print(EventWhen.to_json())

# convert the object into a dict
event_when_dict = event_when_instance.to_dict()
# create an instance of EventWhen from a dict
event_when_from_dict = EventWhen.from_dict(event_when_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


