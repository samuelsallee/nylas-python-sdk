# ConfigurationAvailabilityOpenHours

Open hours settings for a participant.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**days** | **List[int]** | The days of the week that the open hour settings are applied to. Sunday corresponds to &#x60;0&#x60;, and Saturday corresponds to &#x60;6&#x60;. | [optional] 
**start** | **str** | The start time in 24-hour time format. Single-digit hours doesn&#39;t have a leading zero. The earliest start time is &#x60;0:00&#x60;, and the latest start time is &#x60;23:49&#x60;. | [optional] 
**end** | **str** | The end time in a 24-hour time format. Single-digit hours doesn&#39;t have a leading zero. | [optional] 
**timezone** | **str** | The timezone for this open-hours block, as an [IANA-formatted](https://en.wikipedia.org/wiki/Tz_database) string.  For participant &#x60;open_hours&#x60;, this value applies only to the open-hours block where you define it and overrides the participant&#39;s &#x60;timezone&#x60;. If you omit it, Scheduler uses the participant&#39;s &#x60;timezone&#x60;, then &#x60;event_booking.timezone&#x60;.  For &#x60;default_open_hours&#x60; in Scheduler configurations, set &#x60;event_booking.timezone&#x60; to control the timezone that Scheduler uses when evaluating default open hours. | [optional] 
**exdates** | **List[str]** | A list of dates that are excluded from the open hours. Dates should be formatted as &#x60;YYYY-MM-DD&#x60;. | [optional] 

## Example

```python
from nylas_python_sdk.models.configuration_availability_open_hours import ConfigurationAvailabilityOpenHours

# TODO update the JSON string below
json = "{}"
# create an instance of ConfigurationAvailabilityOpenHours from a JSON string
configuration_availability_open_hours_instance = ConfigurationAvailabilityOpenHours.from_json(json)
# print the JSON string representation of the object
print(ConfigurationAvailabilityOpenHours.to_json())

# convert the object into a dict
configuration_availability_open_hours_dict = configuration_availability_open_hours_instance.to_dict()
# create an instance of ConfigurationAvailabilityOpenHours from a dict
configuration_availability_open_hours_from_dict = ConfigurationAvailabilityOpenHours.from_dict(configuration_availability_open_hours_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


