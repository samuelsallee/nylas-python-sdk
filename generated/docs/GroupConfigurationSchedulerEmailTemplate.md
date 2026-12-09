# GroupConfigurationSchedulerEmailTemplate

Template settings for email notifications.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**booking_confirmed** | [**GroupConfigurationSchedulerEmailTemplateBookingConfirmed**](GroupConfigurationSchedulerEmailTemplateBookingConfirmed.md) |  | [optional] 

## Example

```python
from nylas_python_sdk.models.group_configuration_scheduler_email_template import GroupConfigurationSchedulerEmailTemplate

# TODO update the JSON string below
json = "{}"
# create an instance of GroupConfigurationSchedulerEmailTemplate from a JSON string
group_configuration_scheduler_email_template_instance = GroupConfigurationSchedulerEmailTemplate.from_json(json)
# print the JSON string representation of the object
print(GroupConfigurationSchedulerEmailTemplate.to_json())

# convert the object into a dict
group_configuration_scheduler_email_template_dict = group_configuration_scheduler_email_template_instance.to_dict()
# create an instance of GroupConfigurationSchedulerEmailTemplate from a dict
group_configuration_scheduler_email_template_from_dict = GroupConfigurationSchedulerEmailTemplate.from_dict(group_configuration_scheduler_email_template_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


