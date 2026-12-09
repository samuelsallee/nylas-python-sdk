# ConfigurationSchedulerEmailTemplateBookingConfirmed

Configurable settings specifically for booking confirmed emails.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**title** | **str** | The title to replace the default &#39;Booking Confirmed&#39; title. This doesn&#39;t change the email subject line. Only visible in emails sent to guests. | [optional] 
**body** | **str** | The additional body to be appended after the default body. Only visible in emails sent to guests. | [optional] 

## Example

```python
from nylas_python_sdk.models.configuration_scheduler_email_template_booking_confirmed import ConfigurationSchedulerEmailTemplateBookingConfirmed

# TODO update the JSON string below
json = "{}"
# create an instance of ConfigurationSchedulerEmailTemplateBookingConfirmed from a JSON string
configuration_scheduler_email_template_booking_confirmed_instance = ConfigurationSchedulerEmailTemplateBookingConfirmed.from_json(json)
# print the JSON string representation of the object
print(ConfigurationSchedulerEmailTemplateBookingConfirmed.to_json())

# convert the object into a dict
configuration_scheduler_email_template_booking_confirmed_dict = configuration_scheduler_email_template_booking_confirmed_instance.to_dict()
# create an instance of ConfigurationSchedulerEmailTemplateBookingConfirmed from a dict
configuration_scheduler_email_template_booking_confirmed_from_dict = ConfigurationSchedulerEmailTemplateBookingConfirmed.from_dict(configuration_scheduler_email_template_booking_confirmed_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


