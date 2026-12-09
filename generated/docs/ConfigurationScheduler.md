# ConfigurationScheduler


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**additional_fields** | [**Dict[str, ConfigurationSchedulerAdditionalFields]**](ConfigurationSchedulerAdditionalFields.md) |  | [optional] 
**available_days_in_future** | **int** | The number of days in the future that Scheduler is available for scheduling events. | [optional] [default to 30]
**min_booking_notice** | **int** | The minimum number of minutes in the future that a user can make a new booking. This field may be &#x60;null&#x60; if not explicitly set on the configuration; treat &#x60;null&#x60; the same as &#x60;60&#x60; (the default behavior). | [optional] [default to 60]
**min_cancellation_notice** | **int** | The minimum number of minutes before a booking can be cancelled. | [optional] [default to 0]
**cancellation_policy** | **str** | A message about the cancellation policy to display to users when booking an event. | [optional] 
**rescheduling_url** | **str** | The URL used to reschedule bookings. This URL is included in confirmation messages. | [optional] 
**cancellation_url** | **str** | The URL used to cancel bookings. This URL is included in confirmation messages. | [optional] 
**organizer_confirmation_url** | **str** | The URL used to confirm or cancel pending bookings. This URL is included in booking request messages. | [optional] 
**confirmation_redirect_url** | **str** | The URL that Nylas redirects the user to when the booking is confirmed. | [optional] 
**hide_rescheduling_options** | **bool** | If &#x60;true&#x60;, the option to reschedule an event is hidden in booking confirmations and email notifications. | [optional] [default to False]
**hide_cancellation_options** | **bool** | If &#x60;true&#x60;, the option to cancel an event is hidden in booking confirmations and email notifications. | [optional] [default to False]
**hide_additional_guests** | **bool** | Whether to hide the **Additional guests** field on the Scheduling Page. If &#x60;true&#x60;, guests cannot invite additional guests to the event. | [optional] [default to False]
**notetaker_settings** | [**ConfigurationSchedulerNotetakerSettings**](ConfigurationSchedulerNotetakerSettings.md) |  | [optional] 
**email_template** | [**ConfigurationSchedulerEmailTemplate**](ConfigurationSchedulerEmailTemplate.md) |  | [optional] 

## Example

```python
from nylas_python_sdk.models.configuration_scheduler import ConfigurationScheduler

# TODO update the JSON string below
json = "{}"
# create an instance of ConfigurationScheduler from a JSON string
configuration_scheduler_instance = ConfigurationScheduler.from_json(json)
# print the JSON string representation of the object
print(ConfigurationScheduler.to_json())

# convert the object into a dict
configuration_scheduler_dict = configuration_scheduler_instance.to_dict()
# create an instance of ConfigurationScheduler from a dict
configuration_scheduler_from_dict = ConfigurationScheduler.from_dict(configuration_scheduler_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


