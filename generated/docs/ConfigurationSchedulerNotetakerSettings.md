# ConfigurationSchedulerNotetakerSettings

Settings for automatically adding a Notetaker bot to bookings created with this configuration. When enabled, Notetaker joins the meeting to record, transcribe, and optionally generate summaries and action items. Requires `event_booking.conferencing` to be configured.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**enabled** | **bool** | When &#x60;true&#x60;, automatically creates a Notetaker bot for bookings made with this configuration. The bot joins the meeting at the scheduled time to record and transcribe. | [optional] [default to False]
**show_ui_consent_message** | **bool** | When &#x60;true&#x60;, displays a consent message in the Scheduler UI informing guests that the meeting will be recorded. | [optional] [default to True]
**notetaker_name** | **str** | The display name for the Notetaker bot that joins the meeting. Maximum 255 characters. Required when &#x60;enabled&#x60; is &#x60;true&#x60;. | [optional] 
**meeting_settings** | [**MeetingSettings**](MeetingSettings.md) |  | [optional] 

## Example

```python
from nylas_python_sdk.models.configuration_scheduler_notetaker_settings import ConfigurationSchedulerNotetakerSettings

# TODO update the JSON string below
json = "{}"
# create an instance of ConfigurationSchedulerNotetakerSettings from a JSON string
configuration_scheduler_notetaker_settings_instance = ConfigurationSchedulerNotetakerSettings.from_json(json)
# print the JSON string representation of the object
print(ConfigurationSchedulerNotetakerSettings.to_json())

# convert the object into a dict
configuration_scheduler_notetaker_settings_dict = configuration_scheduler_notetaker_settings_instance.to_dict()
# create an instance of ConfigurationSchedulerNotetakerSettings from a dict
configuration_scheduler_notetaker_settings_from_dict = ConfigurationSchedulerNotetakerSettings.from_dict(configuration_scheduler_notetaker_settings_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


