# EventReminders

A list of reminders to generate for the event. If not defined, Nylas uses the provider's default settings.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**use_default** | **bool** | When &#x60;true&#x60;, the event uses the calendar&#39;s default reminder settings. This field may be &#x60;null&#x60; if reminders are not explicitly configured.  - **Google**: Generates a &#x60;popup&#x60;-style reminder 10 minutes before the event begins. - **Microsoft**: Generates a reminder 15 minutes before the event begins. - **iCloud**: Does not generate a reminder. - **EWS**: Generates a &#x60;display&#x60;-style reminder 15 minutes before the event begins. | [optional] 
**overrides** | [**List[EventRemindersOverridesInner]**](EventRemindersOverridesInner.md) | A list of reminders for the event to use when &#x60;use_default&#x60; is &#x60;false&#x60;. If this field is empty or omitted, and &#x60;use_default&#x60; is &#x60;false&#x60;, the event does not send reminders. If &#x60;true&#x60;, Nylas generates both the default event reminder and any reminders in the &#x60;overrides&#x60; list.  You cannot set reminder overrides if &#x60;use_default&#x60; is &#x60;true&#x60;.  For Microsoft Graph, EWS, and iCloud, you can set only one reminder per event.  This field may be &#x60;null&#x60; if no reminder overrides have been set. Treat &#x60;null&#x60; the same as an empty array. | [optional] 

## Example

```python
from nylas_python_sdk.models.event_reminders import EventReminders

# TODO update the JSON string below
json = "{}"
# create an instance of EventReminders from a JSON string
event_reminders_instance = EventReminders.from_json(json)
# print the JSON string representation of the object
print(EventReminders.to_json())

# convert the object into a dict
event_reminders_dict = event_reminders_instance.to_dict()
# create an instance of EventReminders from a dict
event_reminders_from_dict = EventReminders.from_dict(event_reminders_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


