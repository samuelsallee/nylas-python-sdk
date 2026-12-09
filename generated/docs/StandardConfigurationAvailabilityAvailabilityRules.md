# StandardConfigurationAvailabilityAvailabilityRules

A list of availability rules that apply to all participants.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**availability_method** | **str** | The method Nylas uses to calculate availability for all participants. | [optional] 
**buffer** | [**StandardConfigurationAvailabilityAvailabilityRulesBuffer**](StandardConfigurationAvailabilityAvailabilityRulesBuffer.md) |  | [optional] 

## Example

```python
from nylas_python_sdk.models.standard_configuration_availability_availability_rules import StandardConfigurationAvailabilityAvailabilityRules

# TODO update the JSON string below
json = "{}"
# create an instance of StandardConfigurationAvailabilityAvailabilityRules from a JSON string
standard_configuration_availability_availability_rules_instance = StandardConfigurationAvailabilityAvailabilityRules.from_json(json)
# print the JSON string representation of the object
print(StandardConfigurationAvailabilityAvailabilityRules.to_json())

# convert the object into a dict
standard_configuration_availability_availability_rules_dict = standard_configuration_availability_availability_rules_instance.to_dict()
# create an instance of StandardConfigurationAvailabilityAvailabilityRules from a dict
standard_configuration_availability_availability_rules_from_dict = StandardConfigurationAvailabilityAvailabilityRules.from_dict(standard_configuration_availability_availability_rules_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


