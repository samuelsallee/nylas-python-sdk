# ConfigurationAvailabilityRulesDefaultSpecificTimeAvailabilityInner


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**var_date** | **str** | The date in YYYY-MM-DD format. | 
**start** | **str** | The start time in HH:MM format (24-hour clock). Use \&quot;00:00\&quot; with end \&quot;00:00\&quot; to mark the date as closed/unavailable. | 
**end** | **str** | The end time in HH:MM format (24-hour clock). | 
**timezone** | **str** | The timezone for this specific date entry (e.g., \&quot;America/New_York\&quot;). Required when using default_specific_time_availability to ensure proper timezone conversion across participants. When specified, &#x60;event_booking.timezone&#x60; must also be set. | [optional] 

## Example

```python
from nylas_python_sdk.models.configuration_availability_rules_default_specific_time_availability_inner import ConfigurationAvailabilityRulesDefaultSpecificTimeAvailabilityInner

# TODO update the JSON string below
json = "{}"
# create an instance of ConfigurationAvailabilityRulesDefaultSpecificTimeAvailabilityInner from a JSON string
configuration_availability_rules_default_specific_time_availability_inner_instance = ConfigurationAvailabilityRulesDefaultSpecificTimeAvailabilityInner.from_json(json)
# print the JSON string representation of the object
print(ConfigurationAvailabilityRulesDefaultSpecificTimeAvailabilityInner.to_json())

# convert the object into a dict
configuration_availability_rules_default_specific_time_availability_inner_dict = configuration_availability_rules_default_specific_time_availability_inner_instance.to_dict()
# create an instance of ConfigurationAvailabilityRulesDefaultSpecificTimeAvailabilityInner from a dict
configuration_availability_rules_default_specific_time_availability_inner_from_dict = ConfigurationAvailabilityRulesDefaultSpecificTimeAvailabilityInner.from_dict(configuration_availability_rules_default_specific_time_availability_inner_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


