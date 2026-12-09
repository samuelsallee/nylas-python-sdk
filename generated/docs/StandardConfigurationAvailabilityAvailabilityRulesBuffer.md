# StandardConfigurationAvailabilityAvailabilityRulesBuffer

A list of rules that set buffer time around events for all participants.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**after** | **int** | The amount of buffer time to add after meetings. For example, if an account has a meeting scheduled from 10:00–11:00a.m., and you set an after buffer of 15 minutes, Nylas treats 10:00–11:15a.m. as busy. | [optional] 
**before** | **int** | The amount of buffer time to add before meetings. For example, if an account has a meeting scheduled from 10:00–11:00a.m., and you set a before buffer of 30 minutes, Nylas treats 9:30–11:00a.m. as busy. | [optional] 

## Example

```python
from nylas_python_sdk.models.standard_configuration_availability_availability_rules_buffer import StandardConfigurationAvailabilityAvailabilityRulesBuffer

# TODO update the JSON string below
json = "{}"
# create an instance of StandardConfigurationAvailabilityAvailabilityRulesBuffer from a JSON string
standard_configuration_availability_availability_rules_buffer_instance = StandardConfigurationAvailabilityAvailabilityRulesBuffer.from_json(json)
# print the JSON string representation of the object
print(StandardConfigurationAvailabilityAvailabilityRulesBuffer.to_json())

# convert the object into a dict
standard_configuration_availability_availability_rules_buffer_dict = standard_configuration_availability_availability_rules_buffer_instance.to_dict()
# create an instance of StandardConfigurationAvailabilityAvailabilityRulesBuffer from a dict
standard_configuration_availability_availability_rules_buffer_from_dict = StandardConfigurationAvailabilityAvailabilityRulesBuffer.from_dict(standard_configuration_availability_availability_rules_buffer_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


