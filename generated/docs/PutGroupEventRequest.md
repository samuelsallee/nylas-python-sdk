# PutGroupEventRequest


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**calendar_id** | **str** | The ID of the calendar that holds the group event. | 
**capacity** | **int** | The maximum number of attendees allowed in the event. | [optional] 
**conferencing** | [**PutGroupEventRequestConferencing**](PutGroupEventRequestConferencing.md) |  | [optional] 
**description** | **str** | A brief description of the group event (for example, its agenda). Nylas might return the description as an HTML string, depending on how the provider formats it. | [optional] 
**location** | **str** | The location of the group event (for example, a physical address or the name of a meeting room). | [optional] 
**hide_participants** | **bool** | When &#x60;true&#x60;, hides the event&#39;s list of participants. | [optional] 
**notify_participants** | **bool** | Whether to send email notifications to the event&#39;s participants. | [optional] 
**participants** | [**List[CreateGroupEventRequestParticipantsInner]**](CreateGroupEventRequestParticipantsInner.md) | A list of participants to add to the group event. Nylas adds participants that aren&#39;t already on the event and keeps the existing participants. | [optional] 
**recurrence** | **List[str]** | An array of &#x60;RRULE&#x60; and &#x60;EXDATE&#x60; strings. Nylas includes this field only if the event is the main (master) event. See [RFC-5545](https://tools.ietf.org/html/rfc5545#section-3.8.5) for more details. You can use [this tool](https://jkbrzt.github.io/rrule/) to learn more about the &#x60;RRULE&#x60; spec.  Events inherit their timezone from the &#x60;when&#x60; object. Nylas recommends that you use the &#x60;when&#x60; object to specify the event&#39;s start and end time.  Provider specifics:   - Agent Accounts and virtual calendars don&#39;t support &#x60;DTSTART&#x60; or &#x60;TZID&#x60;. Nylas uses the event&#39;s &#x60;when&#x60; values as the start of the series instead.   - iCloud accounts do _not_ support recurring events for group events   - Microsoft Graph adds one day to the &#x60;UNTIL&#x60; date. | [optional] 
**title** | **str** | The name of the event. | [optional] 
**when** | [**CreateGroupEventRequestWhen**](CreateGroupEventRequestWhen.md) |  | [optional] 

## Example

```python
from nylas_python_sdk.models.put_group_event_request import PutGroupEventRequest

# TODO update the JSON string below
json = "{}"
# create an instance of PutGroupEventRequest from a JSON string
put_group_event_request_instance = PutGroupEventRequest.from_json(json)
# print the JSON string representation of the object
print(PutGroupEventRequest.to_json())

# convert the object into a dict
put_group_event_request_dict = put_group_event_request_instance.to_dict()
# create an instance of PutGroupEventRequest from a dict
put_group_event_request_from_dict = PutGroupEventRequest.from_dict(put_group_event_request_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


