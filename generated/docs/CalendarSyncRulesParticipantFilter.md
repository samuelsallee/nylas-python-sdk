# CalendarSyncRulesParticipantFilter

Specify filters to determine which events Notetaker should join, based on the number of participants. If you don't specify any settings, a Notetaker joins meetings regardless of participants.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**participants_gte** | **int** | Join all events where the number of participants is greater than or equal to the specified value. | [optional] 
**participants_lte** | **int** | Join all events where the number of participants is less than or equal to the specified value. | [optional] 

## Example

```python
from nylas_python_sdk.models.calendar_sync_rules_participant_filter import CalendarSyncRulesParticipantFilter

# TODO update the JSON string below
json = "{}"
# create an instance of CalendarSyncRulesParticipantFilter from a JSON string
calendar_sync_rules_participant_filter_instance = CalendarSyncRulesParticipantFilter.from_json(json)
# print the JSON string representation of the object
print(CalendarSyncRulesParticipantFilter.to_json())

# convert the object into a dict
calendar_sync_rules_participant_filter_dict = calendar_sync_rules_participant_filter_instance.to_dict()
# create an instance of CalendarSyncRulesParticipantFilter from a dict
calendar_sync_rules_participant_filter_from_dict = CalendarSyncRulesParticipantFilter.from_dict(calendar_sync_rules_participant_filter_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


