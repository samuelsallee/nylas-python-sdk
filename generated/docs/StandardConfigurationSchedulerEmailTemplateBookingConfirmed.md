# StandardConfigurationSchedulerEmailTemplateBookingConfirmed

Template settings for confirmation notifications.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**body** | **str** | The body text of the message. | [optional] 
**title** | **str** | The title of the message. | [optional] 

## Example

```python
from nylas_python_sdk.models.standard_configuration_scheduler_email_template_booking_confirmed import StandardConfigurationSchedulerEmailTemplateBookingConfirmed

# TODO update the JSON string below
json = "{}"
# create an instance of StandardConfigurationSchedulerEmailTemplateBookingConfirmed from a JSON string
standard_configuration_scheduler_email_template_booking_confirmed_instance = StandardConfigurationSchedulerEmailTemplateBookingConfirmed.from_json(json)
# print the JSON string representation of the object
print(StandardConfigurationSchedulerEmailTemplateBookingConfirmed.to_json())

# convert the object into a dict
standard_configuration_scheduler_email_template_booking_confirmed_dict = standard_configuration_scheduler_email_template_booking_confirmed_instance.to_dict()
# create an instance of StandardConfigurationSchedulerEmailTemplateBookingConfirmed from a dict
standard_configuration_scheduler_email_template_booking_confirmed_from_dict = StandardConfigurationSchedulerEmailTemplateBookingConfirmed.from_dict(standard_configuration_scheduler_email_template_booking_confirmed_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


