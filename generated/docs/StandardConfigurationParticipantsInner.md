# StandardConfigurationParticipantsInner


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**availability** | [**StandardConfigurationParticipantsInnerAvailability**](StandardConfigurationParticipantsInnerAvailability.md) |  | [optional] 
**booking** | [**StandardConfigurationParticipantsInnerBooking**](StandardConfigurationParticipantsInnerBooking.md) |  | [optional] 
**grant_id** | **str** | The participant&#39;s grant ID. | [optional] 
**email** | **str** | The participant&#39;s email address. | [optional] 
**name** | **str** | The participant&#39;s name. | [optional] 
**is_organizer** | **bool** | When &#x60;true&#x60;, shows that the participant is the organizer of the event. | [optional] 

## Example

```python
from nylas_python_sdk.models.standard_configuration_participants_inner import StandardConfigurationParticipantsInner

# TODO update the JSON string below
json = "{}"
# create an instance of StandardConfigurationParticipantsInner from a JSON string
standard_configuration_participants_inner_instance = StandardConfigurationParticipantsInner.from_json(json)
# print the JSON string representation of the object
print(StandardConfigurationParticipantsInner.to_json())

# convert the object into a dict
standard_configuration_participants_inner_dict = standard_configuration_participants_inner_instance.to_dict()
# create an instance of StandardConfigurationParticipantsInner from a dict
standard_configuration_participants_inner_from_dict = StandardConfigurationParticipantsInner.from_dict(standard_configuration_participants_inner_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


