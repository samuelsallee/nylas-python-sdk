# StandardConfigurationAvailability

The rules that determine available time slots for the event.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**availability_rules** | [**StandardConfigurationAvailabilityAvailabilityRules**](StandardConfigurationAvailabilityAvailabilityRules.md) |  | [optional] 
**duration_minutes** | **int** | The total duration of the event, in minutes. | [optional] 
**interval_minutes** | **int** | The interval between meetings, in minutes. | [optional] 
**round_to** | **int** | Nylas rounds each time slot to the nearest &#x60;round_to&#x60; value. For example, if a time slot starts at 9:05a.m. and &#x60;round_to&#x60; is set to 15, Nylas rounds it to 9:15a.m. | [optional] 

## Example

```python
from nylas_python_sdk.models.standard_configuration_availability import StandardConfigurationAvailability

# TODO update the JSON string below
json = "{}"
# create an instance of StandardConfigurationAvailability from a JSON string
standard_configuration_availability_instance = StandardConfigurationAvailability.from_json(json)
# print the JSON string representation of the object
print(StandardConfigurationAvailability.to_json())

# convert the object into a dict
standard_configuration_availability_dict = standard_configuration_availability_instance.to_dict()
# create an instance of StandardConfigurationAvailability from a dict
standard_configuration_availability_from_dict = StandardConfigurationAvailability.from_dict(standard_configuration_availability_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


