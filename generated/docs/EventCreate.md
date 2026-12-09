# EventCreate


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**busy** | **bool** | When &#x60;true&#x60;, shows the event&#39;s time block as \&quot;busy\&quot; on shared or public calendars. This might be called \&quot;transparency\&quot; in some systems. This field may be &#x60;null&#x60; if not explicitly set. Treat &#x60;null&#x60; the same as &#x60;true&#x60; (the default behavior). | [optional] 
**capacity** | **int** | The maximum number of participants that can attend the event. | [optional] 
**conferencing** | [**EventConferencingRequest**](EventConferencingRequest.md) |  | [optional] 
**description** | **str** | A brief description of the event (for example, its agenda). Nylas might return the description as an HTML string, depending on how the provider formats it.  For Google accounts, this field accepts a maximum of 8,192 characters. | [optional] 
**hide_participants** | **bool** | When &#x60;true&#x60;, hides the event&#39;s list of participants. | [optional] 
**location** | **str** | The location of the event (for example, a physical address or the name of a meeting room).  For Agent Account events, this field accepts a maximum of 255 characters. | [optional] 
**metadata** | **Dict[str, str]** | The metadata associated with the object. For more information, see [Metadata](/docs/reference/api/#metadata). | [optional] 
**notetaker** | [**EventSync**](EventSync.md) |  | [optional] 
**participants** | [**List[EventParticipantsCreateUpdate]**](EventParticipantsCreateUpdate.md) |  | [optional] 
**resources** | [**List[EventResources]**](EventResources.md) |  | [optional] 
**recurrence** | **List[str]** | An array of &#x60;RRULE&#x60; and &#x60;EXDATE&#x60; strings. Nylas includes this field only if the event is the main (master) event. See [RFC-5545](https://tools.ietf.org/html/rfc5545#section-3.8.5) for more details. You can use [this tool](https://jkbrzt.github.io/rrule/) to learn more about the &#x60;RRULE&#x60; spec.  Events inherit their timezone from the &#x60;when&#x60; object. Nylas recommends that you use the &#x60;when&#x60; object to specify the event&#39;s start and end time.  Provider specifics: - On some providers, &#x60;EXDATE&#x60; might not include exception or cancelled event timestamps. When this happens, Nylas represents those event instances as separate objects in its responses. - Agent Accounts and virtual calendars don&#39;t support &#x60;DTSTART&#x60; or &#x60;TZID&#x60;. Nylas uses the event&#39;s &#x60;when&#x60; values as the start of the series instead. - iCloud accounts do _not_ support changing an event from recurring to non-recurring. You can create, update, or delete information on recurring events. - Microsoft Graph adds one day to the &#x60;UNTIL&#x60; date. | [optional] 
**reminders** | [**EventRemindersCreate**](EventRemindersCreate.md) |  | [optional] 
**title** | **str** | The name of the event. | [optional] 
**visibility** | [**EventVisibility**](EventVisibility.md) |  | [optional] 
**when** | [**EventWhen**](EventWhen.md) |  | 

## Example

```python
from nylas_python_sdk.models.event_create import EventCreate

# TODO update the JSON string below
json = "{}"
# create an instance of EventCreate from a JSON string
event_create_instance = EventCreate.from_json(json)
# print the JSON string representation of the object
print(EventCreate.to_json())

# convert the object into a dict
event_create_dict = event_create_instance.to_dict()
# create an instance of EventCreate from a dict
event_create_from_dict = EventCreate.from_dict(event_create_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


