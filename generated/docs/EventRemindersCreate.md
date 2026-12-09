# EventRemindersCreate

A list of reminders to send for the event. If left empty or omitted, the event uses the provider defaults.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**use_default** | **bool** | When &#x60;true&#x60;, the event uses the calendar&#39;s default reminder settings.  - **Google**: Generates a &#x60;popup&#x60;-style reminder 10 minutes before the event begins. - **Microsoft**: Generates a reminder 15 minutes before the event begins. - **iCloud**: Does not generate a reminder. - **EWS**: Generates a &#x60;display&#x60;-style reminder 15 minutes before the event begins. | [optional] 
**overrides** | [**List[OverridesInner]**](OverridesInner.md) | A list of reminders for the event to use when &#x60;use_default&#x60; is &#x60;false&#x60;. If this field is empty or omitted, and &#x60;use_default&#x60; is &#x60;false&#x60;, the event does not send reminders. If &#x60;true&#x60;, Nylas generates both the default event reminder and any reminders in the &#x60;overrides&#x60; list.  You cannot set reminder overrides if &#x60;use_default&#x60; is &#x60;true&#x60;.  For Microsoft Graph, EWS, and iCloud, you can set only one reminder per event. | [optional] 

## Example

```python
from nylas_python_sdk.models.event_reminders_create import EventRemindersCreate

# TODO update the JSON string below
json = "{}"
# create an instance of EventRemindersCreate from a JSON string
event_reminders_create_instance = EventRemindersCreate.from_json(json)
# print the JSON string representation of the object
print(EventRemindersCreate.to_json())

# convert the object into a dict
event_reminders_create_dict = event_reminders_create_instance.to_dict()
# create an instance of EventRemindersCreate from a dict
event_reminders_create_from_dict = EventRemindersCreate.from_dict(event_reminders_create_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


