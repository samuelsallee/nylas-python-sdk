# ConfigurationSchedulerEmailTemplate

Configurable settings for booking emails.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**booking_confirmed** | [**ConfigurationSchedulerEmailTemplateBookingConfirmed**](ConfigurationSchedulerEmailTemplateBookingConfirmed.md) |  | [optional] 
**logo** | **str** | The URL of a custom logo that is displayed at the top of the booking email. Replaces the default Nylas logo. The URL needs to be publicly accessible. | [optional] 
**show_nylas_branding** | **bool** | When &#x60;true&#x60;, displays Nylas branding in the booking email. | [optional] [default to True]

## Example

```python
from nylas_python_sdk.models.configuration_scheduler_email_template import ConfigurationSchedulerEmailTemplate

# TODO update the JSON string below
json = "{}"
# create an instance of ConfigurationSchedulerEmailTemplate from a JSON string
configuration_scheduler_email_template_instance = ConfigurationSchedulerEmailTemplate.from_json(json)
# print the JSON string representation of the object
print(ConfigurationSchedulerEmailTemplate.to_json())

# convert the object into a dict
configuration_scheduler_email_template_dict = configuration_scheduler_email_template_instance.to_dict()
# create an instance of ConfigurationSchedulerEmailTemplate from a dict
configuration_scheduler_email_template_from_dict = ConfigurationSchedulerEmailTemplate.from_dict(configuration_scheduler_email_template_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


