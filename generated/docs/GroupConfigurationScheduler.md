# GroupConfigurationScheduler


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**available_days_in_future** | **int** | The number of days in the future that Scheduler is available for scheduling events. | [optional] 
**cancellation_policy** | **str** | A message about the cancellation policy to display to users when booking an event. | [optional] 
**rescheduling_url** | **str** | The URL used to reschedule bookings. This URL is included in confirmation messages. | [optional] 
**cancellation_url** | **str** | The URL used to cancel bookings. This URL is included in confirmation messages. | [optional] 
**organizer_confirmation_url** | **str** | The URL used to confirm or cancel pending bookings. This URL is included in booking request messages. | [optional] 
**confirmation_redirect_url** | **str** | The URL that Nylas redirects the user to when the booking is confirmed. | [optional] 
**hide_rescheduling_options** | **bool** | If &#x60;true&#x60;, the option to reschedule an event is hidden in booking confirmations and email notifications. | [optional] [default to False]
**hide_cancellation_options** | **bool** | If &#x60;true&#x60;, the option to cancel an event is hidden in booking confirmations and email notifications. | [optional] [default to False]
**hide_additional_guests** | **bool** | Whether to hide the **Additional guests** field on the Scheduling Page. If &#x60;true&#x60;, guests cannot invite additional guests to the event. | [optional] [default to False]
**notetaker_settings** | [**PropertiesNotetakerSettings**](PropertiesNotetakerSettings.md) |  | [optional] 
**email_template** | [**GroupConfigurationSchedulerEmailTemplate**](GroupConfigurationSchedulerEmailTemplate.md) |  | [optional] 
**min_booking_notice** | **int** | The minimum number of minutes in the future that a user can schedule a new booking. This field may be &#x60;null&#x60; if not explicitly set; treat &#x60;null&#x60; the same as &#x60;60&#x60;. | [optional] 
**min_cancellation_notice** | **int** | The minimum amount of time before a meeting that the booking can still be cancelled, in minutes. | [optional] 

## Example

```python
from nylas_python_sdk.models.group_configuration_scheduler import GroupConfigurationScheduler

# TODO update the JSON string below
json = "{}"
# create an instance of GroupConfigurationScheduler from a JSON string
group_configuration_scheduler_instance = GroupConfigurationScheduler.from_json(json)
# print the JSON string representation of the object
print(GroupConfigurationScheduler.to_json())

# convert the object into a dict
group_configuration_scheduler_dict = group_configuration_scheduler_instance.to_dict()
# create an instance of GroupConfigurationScheduler from a dict
group_configuration_scheduler_from_dict = GroupConfigurationScheduler.from_dict(group_configuration_scheduler_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


