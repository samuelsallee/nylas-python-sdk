# ConfigurationParticipantsSpecificTimeAvailabilityInner


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**var_date** | **str** | The date in YYYY-MM-DD format. | 
**start** | **str** | The start time in HH:MM format (24-hour clock). Use \&quot;00:00\&quot; with end \&quot;00:00\&quot; to explicitly mark this date as unavailable. | 
**end** | **str** | The end time in HH:MM format (24-hour clock). | 
**timezone** | **str** | The timezone for this specific date (e.g., \&quot;America/New_York\&quot;). Optional for participant-level entries. Uses the participant&#39;s timezone if not specified. | [optional] 

## Example

```python
from nylas_python_sdk.models.configuration_participants_specific_time_availability_inner import ConfigurationParticipantsSpecificTimeAvailabilityInner

# TODO update the JSON string below
json = "{}"
# create an instance of ConfigurationParticipantsSpecificTimeAvailabilityInner from a JSON string
configuration_participants_specific_time_availability_inner_instance = ConfigurationParticipantsSpecificTimeAvailabilityInner.from_json(json)
# print the JSON string representation of the object
print(ConfigurationParticipantsSpecificTimeAvailabilityInner.to_json())

# convert the object into a dict
configuration_participants_specific_time_availability_inner_dict = configuration_participants_specific_time_availability_inner_instance.to_dict()
# create an instance of ConfigurationParticipantsSpecificTimeAvailabilityInner from a dict
configuration_participants_specific_time_availability_inner_from_dict = ConfigurationParticipantsSpecificTimeAvailabilityInner.from_dict(configuration_participants_specific_time_availability_inner_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


