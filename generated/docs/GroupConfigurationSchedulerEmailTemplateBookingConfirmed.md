# GroupConfigurationSchedulerEmailTemplateBookingConfirmed

Template settings for confirmation notifications.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**body** | **str** | The body text of the message. | [optional] 
**title** | **str** | The title of the message. | [optional] 

## Example

```python
from nylas_python_sdk.models.group_configuration_scheduler_email_template_booking_confirmed import GroupConfigurationSchedulerEmailTemplateBookingConfirmed

# TODO update the JSON string below
json = "{}"
# create an instance of GroupConfigurationSchedulerEmailTemplateBookingConfirmed from a JSON string
group_configuration_scheduler_email_template_booking_confirmed_instance = GroupConfigurationSchedulerEmailTemplateBookingConfirmed.from_json(json)
# print the JSON string representation of the object
print(GroupConfigurationSchedulerEmailTemplateBookingConfirmed.to_json())

# convert the object into a dict
group_configuration_scheduler_email_template_booking_confirmed_dict = group_configuration_scheduler_email_template_booking_confirmed_instance.to_dict()
# create an instance of GroupConfigurationSchedulerEmailTemplateBookingConfirmed from a dict
group_configuration_scheduler_email_template_booking_confirmed_from_dict = GroupConfigurationSchedulerEmailTemplateBookingConfirmed.from_dict(group_configuration_scheduler_email_template_booking_confirmed_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


