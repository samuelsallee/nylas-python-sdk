# StandardConfigurationSchedulerEmailTemplate

Template settings for email notifications.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**booking_confirmed** | [**StandardConfigurationSchedulerEmailTemplateBookingConfirmed**](StandardConfigurationSchedulerEmailTemplateBookingConfirmed.md) |  | [optional] 
**organizer_locale** | **str** | The organizer&#39;s locale settings. | [optional] 

## Example

```python
from nylas_python_sdk.models.standard_configuration_scheduler_email_template import StandardConfigurationSchedulerEmailTemplate

# TODO update the JSON string below
json = "{}"
# create an instance of StandardConfigurationSchedulerEmailTemplate from a JSON string
standard_configuration_scheduler_email_template_instance = StandardConfigurationSchedulerEmailTemplate.from_json(json)
# print the JSON string representation of the object
print(StandardConfigurationSchedulerEmailTemplate.to_json())

# convert the object into a dict
standard_configuration_scheduler_email_template_dict = standard_configuration_scheduler_email_template_instance.to_dict()
# create an instance of StandardConfigurationSchedulerEmailTemplate from a dict
standard_configuration_scheduler_email_template_from_dict = StandardConfigurationSchedulerEmailTemplate.from_dict(standard_configuration_scheduler_email_template_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


