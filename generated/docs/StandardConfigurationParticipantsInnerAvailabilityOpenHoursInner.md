# StandardConfigurationParticipantsInnerAvailabilityOpenHoursInner


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**days** | **List[int]** | The days of the week that the open hour settings are applied to. Sunday corresponds to &#x60;0&#x60;, and Saturday corresponds to &#x60;6&#x60;. | [optional] 
**end** | **str** | The end time in 24-hour time format. | [optional] 
**exdates** | **List[str]** | A list of dates that are excluded from the participant&#39;s open hours, in &#x60;YYYY-MM-DD&#x60; format. | [optional] 
**start** | **str** | The start time in 24-hour time format. | [optional] 
**timezone** | **str** | The participant&#39;s timezone as an [IANA-formatted](https://en.wikipedia.org/wiki/Tz_database) string. Nylas uses this when calculating the participant&#39;s open hours and in email notifications. | [optional] 

## Example

```python
from nylas_python_sdk.models.standard_configuration_participants_inner_availability_open_hours_inner import StandardConfigurationParticipantsInnerAvailabilityOpenHoursInner

# TODO update the JSON string below
json = "{}"
# create an instance of StandardConfigurationParticipantsInnerAvailabilityOpenHoursInner from a JSON string
standard_configuration_participants_inner_availability_open_hours_inner_instance = StandardConfigurationParticipantsInnerAvailabilityOpenHoursInner.from_json(json)
# print the JSON string representation of the object
print(StandardConfigurationParticipantsInnerAvailabilityOpenHoursInner.to_json())

# convert the object into a dict
standard_configuration_participants_inner_availability_open_hours_inner_dict = standard_configuration_participants_inner_availability_open_hours_inner_instance.to_dict()
# create an instance of StandardConfigurationParticipantsInnerAvailabilityOpenHoursInner from a dict
standard_configuration_participants_inner_availability_open_hours_inner_from_dict = StandardConfigurationParticipantsInnerAvailabilityOpenHoursInner.from_dict(standard_configuration_participants_inner_availability_open_hours_inner_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


