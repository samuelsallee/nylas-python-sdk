# InlineObject56AllOfData

The contents of `data` depend on the grant and the result:  - For Google, Microsoft, and EWS grants, Nylas omits `data` when the RSVP succeeds. If an error occurs while sending the updated ICS file to the organizer, `data` contains `send_ics_error`. - For Agent Account grants, `data` contains the updated Event object.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**send_ics_error** | [**ICSSendErrorSendIcsError**](ICSSendErrorSendIcsError.md) |  | [optional] 
**busy** | **bool** | If &#x60;true&#x60;, shows the event&#39;s time block as &#x60;busy&#x60; on shared or public calendars. This may be called \&quot;transparency\&quot; in some systems. | [optional] 
**calendar_id** | **str** | The calendar ID associated with the event. If you used the &#x60;calendar_id&#x3D;primary&#x60; query parameter in your request, Nylas returns the real calendar ID instead of &#x60;primary&#x60;.  For Microsoft calendars, there are some cases where the event Nylas returns isn&#39;t associated with a calendar ID. This happens most often when the event is created in a shared calendar.  This field may be &#x60;null&#x60; for certain event types (for example, virtual calendar events). It&#39;s always populated for Agent Account events. | [optional] 
**conferencing** | [**EventConferencingResponse**](EventConferencingResponse.md) |  | [optional] 
**created_at** | **int** | When the event was created, in seconds using the Unix timestamp format. | [optional] 
**creator** | [**EventCommonCreator**](EventCommonCreator.md) |  | [optional] 
**description** | **str** | A brief description of the event (for example, its agenda). The description might be returned as an HTML string, depending on how the provider formats it. For Google accounts, this field accepts a maximum of 8,192 characters. | [optional] 
**text_description** | **str** | A brief text description of the event (for example, its agenda). If the description is HTML-formatted, this field will contain the text version of the description. | [optional] 
**hide_participants** | **bool** | (Not supported for iCloud or EWS events) When &#x60;true&#x60;, hides the event&#39;s list of participants. | [optional] 
**grant_id** | **str** | The ID of grant for the connected user. | [optional] [readonly] 
**html_link** | **str** | (Not supported for EWS events) A link to the event on the provider. | [optional] 
**ical_uid** | **str** | A unique ID that you can use to identify events across calendaring systems, in [iCalendar format](https://datatracker.ietf.org/doc/html/rfc5545#section-3.8.4.7). Recurring events might share the same ID.  Can be &#x60;null&#x60; for events synced before the year 2020. | [optional] 
**id** | **str** | The ID of the event. Event IDs are usually unique to each user, except for Google which maintains the same event ID for an event regardless of the user querying it. | [optional] 
**is_owner** | **bool** | (Agent Accounts only) If &#x60;true&#x60;, the Agent Account grant can act as the organizer of this event. If &#x60;false&#x60;, the event&#39;s organizer is someone the grant can&#39;t act as, such as the sender of an invitation, or the event has no organizer.  Nylas sets &#x60;is_owner&#x60; on every event it returns for an Agent Account grant, and ignores the field in create and update requests. It isn&#39;t included in webhook notifications. &#x60;is_owner&#x60; doesn&#39;t change which edit, RSVP, and delete rules apply to the event. | [optional] [readonly] 
**location** | **str** | The location of the event (for example, a physical address or the name of a meeting room). | [optional] 
**master_event_id** | **str** | If the event is an instance of a recurring event series, this field lists the ID of the parent event. If the parent event belongs to a different calendar that you don&#39;t have access to, or it&#39;s been deleted or cancelled, you can&#39;t retrieve it using this ID. | [optional] 
**metadata** | **Dict[str, str]** | The metadata associated with the object. For more information, see [Metadata](/docs/reference/api/#metadata). | [optional] 
**object** | **str** | The type of object. | [optional] 
**organizer** | [**Organizer**](Organizer.md) |  | [optional] 
**participants** | [**List[EventParticipantsInner]**](EventParticipantsInner.md) | An array of participants invited to the event. The organizer doesn&#39;t need to be explicitly included in this list. | [optional] 
**resources** | [**List[EventResources]**](EventResources.md) | An array of room resource bookings added to the event. | [optional] 
**read_only** | **bool** | If &#x60;true&#x60;, indicates that the event is read-only. The provider sets the &#x60;read_only&#x60; value based on the connected calendar, and you can&#39;t modify it.  In cases where you _can_ update this field on a cloned event (for example, an event imported to your calendar from an email invitation), &#x60;read_only&#x60; is &#x60;true&#x60;.  If the calendar is read-only, all events on the calendar have &#x60;read_only&#x60; set to &#x60;true&#x60;. | [optional] 
**reminders** | [**EventReminders**](EventReminders.md) |  | [optional] 
**recurrence** | **List[str]** | An array of &#x60;RRULE&#x60; and &#x60;EXDATE&#x60; strings. Nylas includes this field only if the event is the main (master) event. See [RFC-5545](https://tools.ietf.org/html/rfc5545#section-3.8.5) for more details. You can use [this tool](https://jkbrzt.github.io/rrule/) to learn more about the &#x60;RRULE&#x60; spec.  Events inherit their timezone from the &#x60;when&#x60; object. Nylas recommends that you use the &#x60;when&#x60; object to specify the event&#39;s start and end time.  Provider specifics: - On some providers, &#x60;EXDATE&#x60; might not include exception or cancelled event timestamps. When this happens, Nylas represents those event instances as separate objects in its responses. - Agent Accounts and virtual calendars don&#39;t support &#x60;DTSTART&#x60; or &#x60;TZID&#x60;. Nylas uses the event&#39;s &#x60;when&#x60; values as the start of the series instead. - iCloud accounts do _not_ support changing an event from recurring to non-recurring. You can create, update, or delete information on recurring events. - Microsoft Graph adds one day to the &#x60;UNTIL&#x60; date. | [optional] 
**sequence** | **int** | The iCalendar sequence number of the event. Not all providers return this field. | [optional] 
**status** | [**EventStatus**](EventStatus.md) |  | [optional] 
**title** | **str** | The name of the event. | [optional] 
**updated_at** | **int** | When the event was last updated, in seconds using the Unix timestamp format. | [optional] 
**visibility** | [**EventVisibility**](EventVisibility.md) |  | [optional] 
**when** | [**EventWhenResponse**](EventWhenResponse.md) |  | [optional] 
**original_start_time** | **int** | (Not supported for virtual calendars, but supported for Agent Accounts) The original start time of the event, in seconds using the Unix timestamp format. This field is present only if the event is an instance of a recurring event. | [optional] 
**notetaker** | [**EventSync**](EventSync.md) |  | [optional] 

## Example

```python
from nylas_python_sdk.models.inline_object56_all_of_data import InlineObject56AllOfData

# TODO update the JSON string below
json = "{}"
# create an instance of InlineObject56AllOfData from a JSON string
inline_object56_all_of_data_instance = InlineObject56AllOfData.from_json(json)
# print the JSON string representation of the object
print(InlineObject56AllOfData.to_json())

# convert the object into a dict
inline_object56_all_of_data_dict = inline_object56_all_of_data_instance.to_dict()
# create an instance of InlineObject56AllOfData from a dict
inline_object56_all_of_data_from_dict = InlineObject56AllOfData.from_dict(inline_object56_all_of_data_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


