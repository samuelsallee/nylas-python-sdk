# ConfigurationAvailability

The rules that determine the available time slots for the event.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**duration_minutes** | **int** | The total number of minutes the event should last. | 
**interval_minutes** | **int** | The interval between meetings. Nylas checks from the nearest interval of the passed &#x60;start_time&#x60;. For example, you schedule 30-minute meetings (&#x60;duration_minutes&#x60;) with 15 minutes between them (&#x60;interval_minutes&#x60;). If you have a meeting starting at 9:59, the API returns times starting at 10:00 (10:00-10:30, 10:15-10:45). | [optional] 
**round_to** | **int** | Nylas rounds each time slot to the nearest &#x60;round_to&#x60; value. For example, if a time slot starts at 9:05a.m. and &#x60;round_to&#x60; is set to &#x60;15&#x60;, Nylas rounds it to 9:15a.m. Must be a multiple of 5 minutes. | [optional] [default to 15]
**availability_rules** | [**ConfigurationAvailabilityRules**](ConfigurationAvailabilityRules.md) |  | [optional] 

## Example

```python
from nylas_python_sdk.models.configuration_availability import ConfigurationAvailability

# TODO update the JSON string below
json = "{}"
# create an instance of ConfigurationAvailability from a JSON string
configuration_availability_instance = ConfigurationAvailability.from_json(json)
# print the JSON string representation of the object
print(ConfigurationAvailability.to_json())

# convert the object into a dict
configuration_availability_dict = configuration_availability_instance.to_dict()
# create an instance of ConfigurationAvailability from a dict
configuration_availability_from_dict = ConfigurationAvailability.from_dict(configuration_availability_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


