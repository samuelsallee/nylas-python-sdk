# AvailabilityOpenHours

A time block when a participant is available for meetings.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**days** | **List[int]** | The days of the week that the open hours settings are applied to. Sunday corresponds to &#x60;0&#x60;, and Saturday corresponds to &#x60;6&#x60;. | 
**timezone** | **str** | The calendar&#39;s time zone as an [IANA-formatted](https://en.wikipedia.org/wiki/Tz_database) string. | 
**start** | **str** | The start time for the open hours settings, in 24-hour time format. Nylas omits leading zeroes.  The minimum start time is &#x60;0:00&#x60;, and the maximum is &#x60;23:49&#x60;. | 
**end** | **str** | The end time for the open hours settings, in 24-hour time format. Nylas omits leading zeroes. | 
**exdates** | **List[str]** | A list of dates that Nylas excludes from the account&#39;s open hours, in &#x60;YYYY-MM-DD&#x60; format. | [optional] 

## Example

```python
from nylas_python_sdk.models.availability_open_hours import AvailabilityOpenHours

# TODO update the JSON string below
json = "{}"
# create an instance of AvailabilityOpenHours from a JSON string
availability_open_hours_instance = AvailabilityOpenHours.from_json(json)
# print the JSON string representation of the object
print(AvailabilityOpenHours.to_json())

# convert the object into a dict
availability_open_hours_dict = availability_open_hours_instance.to_dict()
# create an instance of AvailabilityOpenHours from a dict
availability_open_hours_from_dict = AvailabilityOpenHours.from_dict(availability_open_hours_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


