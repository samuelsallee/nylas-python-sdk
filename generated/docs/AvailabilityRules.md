# AvailabilityRules


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**availability_method** | **str** |  | [optional] [default to 'max-availability']
**buffer** | [**AvailabilityBuffer**](AvailabilityBuffer.md) | The amount of buffer time Nylas adds around existing meetings, in minutes. For example, if an account has a meeting scheduled from 10:00–11:00a.m., and you set a buffer of 30 minutes, Nylas treats 9:30–11:30a.m. as busy. | [optional] 
**default_open_hours** | [**List[AvailabilityOpenHours]**](AvailabilityOpenHours.md) | A default set of open hours to apply to all participants. You can overwrite these open hours for individual participants by specifying &#x60;open_hours&#x60; on the Participant object. | [optional] 
**round_robin_group_id** | **str** | The ID on events that Nylas considers when calculating the order of round-robin participants. This is used for both max-fairness and max-availability calculations.  To calculate participant order correctly, set the metadata key &#x60;key5&#x60; to the same value on any events you want to consider for the current set of round-robin participants. You can set this key to any value that helps you identify events used to calculate availability in this group (for example, &#x60;new_subscriber_onboarding&#x60;).  Scheduler Configurations don&#39;t use this setting. Scheduler ranks hosts from the Configuration&#39;s own bookings. | [optional] 
**tentative_as_busy** | **bool** | (Microsoft and EWS only) When &#x60;true&#x60;, Nylas treats tentative events as busy. | [optional] [default to True]

## Example

```python
from nylas_python_sdk.models.availability_rules import AvailabilityRules

# TODO update the JSON string below
json = "{}"
# create an instance of AvailabilityRules from a JSON string
availability_rules_instance = AvailabilityRules.from_json(json)
# print the JSON string representation of the object
print(AvailabilityRules.to_json())

# convert the object into a dict
availability_rules_dict = availability_rules_instance.to_dict()
# create an instance of AvailabilityRules from a dict
availability_rules_from_dict = AvailabilityRules.from_dict(availability_rules_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


