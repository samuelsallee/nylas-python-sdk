# ConfigurationAvailabilityRules

Availability rules for the scheduling configuration. These rules define how Nylas calculates availability for all participants.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**availability_method** | **str** | The method that Nylas uses to calculate availability for all participants. For one-on-one meetings, the &#x60;availability_method&#x60; is always &#x60;collective&#x60;.  The round-robin methods, &#x60;max-fairness&#x60; and &#x60;max-availability&#x60;, don&#39;t support [Agent Account](/docs/v3/scheduler/agent-accounts/) participants. Use connected grants for round-robin pools. | [optional] [default to 'collective']
**buffer** | [**AvailabilityBuffer**](AvailabilityBuffer.md) | The amount of buffer time to add around existing meetings, in minutes. For example, if an account has a meeting scheduled from 10–11a.m., and you set a buffer of 30 minutes, Nylas treats 9:30–11:30a.m. as busy. | [optional] 
**default_open_hours** | [**List[ConfigurationAvailabilityOpenHours]**](ConfigurationAvailabilityOpenHours.md) | A default set of open hours to apply to participants that don&#39;t define participant-level &#x60;open_hours&#x60;. You can overwrite these open hours for individual participants by specifying &#x60;open_hours&#x60; on the participant object. In Scheduler configurations, set &#x60;event_booking.timezone&#x60; to control the timezone used when Scheduler evaluates default open hours. | [optional] 
**default_specific_time_availability** | [**List[ConfigurationAvailabilityRulesDefaultSpecificTimeAvailabilityInner]**](ConfigurationAvailabilityRulesDefaultSpecificTimeAvailabilityInner.md) | Default specific date and time availability that applies to ALL participants in this configuration. These are merged with participant-specific entries, with participant entries taking precedence for the same date. Use this to define organization-wide special hours (e.g., holidays, events). | [optional] 
**only_specific_time_availability** | **bool** | When &#x60;true&#x60;, ALL participants will ONLY be available at times defined in &#x60;default_specific_time_availability&#x60; and their individual &#x60;specific_time_availability&#x60; entries. Regular &#x60;open_hours&#x60; and &#x60;default_open_hours&#x60; are completely ignored.  This is useful for: - Temporary availability windows (e.g., hiring events, special booking periods) - Disabling all availability by setting to &#x60;true&#x60; with no specific dates defined  **Note**: When set at the config level, individual participants cannot override this to &#x60;false&#x60;. | [optional] [default to False]

## Example

```python
from nylas_python_sdk.models.configuration_availability_rules import ConfigurationAvailabilityRules

# TODO update the JSON string below
json = "{}"
# create an instance of ConfigurationAvailabilityRules from a JSON string
configuration_availability_rules_instance = ConfigurationAvailabilityRules.from_json(json)
# print the JSON string representation of the object
print(ConfigurationAvailabilityRules.to_json())

# convert the object into a dict
configuration_availability_rules_dict = configuration_availability_rules_instance.to_dict()
# create an instance of ConfigurationAvailabilityRules from a dict
configuration_availability_rules_from_dict = ConfigurationAvailabilityRules.from_dict(configuration_availability_rules_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


