# StandardConfigurationParticipantsInnerAvailability

The availability settings for the participant.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**calendar_ids** | **List[str]** | A list of calendar IDs used to check the participant&#39;s availability. | [optional] 
**open_hours** | [**List[StandardConfigurationParticipantsInnerAvailabilityOpenHoursInner]**](StandardConfigurationParticipantsInnerAvailabilityOpenHoursInner.md) | An array of objects representing the participant&#39;s open hours. Nylas searches for free time slots within these open hours. | [optional] 

## Example

```python
from nylas_python_sdk.models.standard_configuration_participants_inner_availability import StandardConfigurationParticipantsInnerAvailability

# TODO update the JSON string below
json = "{}"
# create an instance of StandardConfigurationParticipantsInnerAvailability from a JSON string
standard_configuration_participants_inner_availability_instance = StandardConfigurationParticipantsInnerAvailability.from_json(json)
# print the JSON string representation of the object
print(StandardConfigurationParticipantsInnerAvailability.to_json())

# convert the object into a dict
standard_configuration_participants_inner_availability_dict = standard_configuration_participants_inner_availability_instance.to_dict()
# create an instance of StandardConfigurationParticipantsInnerAvailability from a dict
standard_configuration_participants_inner_availability_from_dict = StandardConfigurationParticipantsInnerAvailability.from_dict(standard_configuration_participants_inner_availability_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


