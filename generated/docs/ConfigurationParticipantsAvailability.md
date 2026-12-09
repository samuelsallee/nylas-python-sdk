# ConfigurationParticipantsAvailability

The availability data for the participant. If omitted, the participant is considered to be available at all times. At least one participant must have availability data.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**calendar_ids** | **List[str]** | A list of calendar IDs associated with the participant&#39;s email address. These calendars are used to check the participant&#39;s availability.  For an [Agent Account](/docs/v3/scheduler/agent-accounts/) participant, set this to &#x60;[\&quot;primary\&quot;]&#x60; or to the Agent Account&#39;s email address. Scheduler reads busy time from an Agent Account&#39;s primary calendar only. | 
**open_hours** | [**List[ConfigurationAvailabilityOpenHours]**](ConfigurationAvailabilityOpenHours.md) | An array of objects for the participant&#39;s open hours. Nylas searches for free time slots within these open hours. | [optional] 

## Example

```python
from nylas_python_sdk.models.configuration_participants_availability import ConfigurationParticipantsAvailability

# TODO update the JSON string below
json = "{}"
# create an instance of ConfigurationParticipantsAvailability from a JSON string
configuration_participants_availability_instance = ConfigurationParticipantsAvailability.from_json(json)
# print the JSON string representation of the object
print(ConfigurationParticipantsAvailability.to_json())

# convert the object into a dict
configuration_participants_availability_dict = configuration_participants_availability_instance.to_dict()
# create an instance of ConfigurationParticipantsAvailability from a dict
configuration_participants_availability_from_dict = ConfigurationParticipantsAvailability.from_dict(configuration_participants_availability_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


