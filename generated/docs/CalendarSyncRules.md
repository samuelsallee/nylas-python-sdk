# CalendarSyncRules

Rules for when the Notetaker bot should join a meeting. Optional; can be combined with `notetaker_settings` or with the legacy `meeting_settings` mode.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**event_selection** | [**List[CalendarSyncRulesEventSelectionInner]**](CalendarSyncRulesEventSelectionInner.md) | Specify the types of events Notetaker should join. Each item can be either a single criterion (a string) or a group of criteria (an array of strings). Top-level items are OR&#39;d together; criteria inside a nested array are AND&#39;d together.  Valid criteria: - \&quot;all\&quot;: Join all events with meeting links. - \&quot;external\&quot;: Join all events where the host&#39;s domain differs from any participant&#39;s domain. - \&quot;internal\&quot;: Join all events where the host&#39;s domain matches all participants&#39; domains. - \&quot;own_events\&quot;: Join all events where the user is the host. - \&quot;participant_only\&quot;: Join all events where the user is a participant, but not the host.  Examples: - [\&quot;internal\&quot;, \&quot;own_events\&quot;]: Match events that are internal OR owned by the user. - [[\&quot;own_events\&quot;, \&quot;external\&quot;]]: Match events that are owned by the user AND have at least one external participant. - [\&quot;internal\&quot;, [\&quot;own_events\&quot;, \&quot;external\&quot;]]: Match events that are internal, OR events that are both owned by the user AND have at least one external participant. | [optional] 
**participant_filter** | [**CalendarSyncRulesParticipantFilter**](CalendarSyncRulesParticipantFilter.md) |  | [optional] 

## Example

```python
from nylas_python_sdk.models.calendar_sync_rules import CalendarSyncRules

# TODO update the JSON string below
json = "{}"
# create an instance of CalendarSyncRules from a JSON string
calendar_sync_rules_instance = CalendarSyncRules.from_json(json)
# print the JSON string representation of the object
print(CalendarSyncRules.to_json())

# convert the object into a dict
calendar_sync_rules_dict = calendar_sync_rules_instance.to_dict()
# create an instance of CalendarSyncRules from a dict
calendar_sync_rules_from_dict = CalendarSyncRules.from_dict(calendar_sync_rules_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


