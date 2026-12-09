# ConfigurationParticipants

List of participants for the scheduling Configuration.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**availability** | [**ConfigurationParticipantsAvailability**](ConfigurationParticipantsAvailability.md) |  | 
**booking** | [**ConfigurationParticipantsBooking**](ConfigurationParticipantsBooking.md) |  | 
**email** | **str** | The participant&#39;s email address.  If the participant provides an &#x60;availability&#x60; or &#x60;booking&#x60; block, this email address must be associated with a valid Nylas grant, or the request fails. Participants supplied by email only (no &#x60;availability&#x60; or &#x60;booking&#x60; block) don&#39;t require a grant. They&#39;re treated as notification-only invitees: they still receive scheduling emails, but they don&#39;t affect availability or free-busy calculation and can&#39;t be selected as a round-robin host. | 
**grant_id** | **str** | The participant&#39;s grant ID. | [optional] 
**is_organizer** | **bool** | When &#x60;true&#x60;, indicates that the participant is the organizer of the event.  For non-round-robin meetings, one of the participants must be specified as the organizer. For round-robin meetings, remove the &#x60;is_organizer&#x60; key/value pair or set &#x60;is_organizer&#x60; to &#x60;false&#x60; for all participants. | [optional] [default to False]
**name** | **str** | The participant&#39;s name. | [optional] 
**specific_time_availability** | [**List[ConfigurationParticipantsSpecificTimeAvailabilityInner]**](ConfigurationParticipantsSpecificTimeAvailabilityInner.md) | A specific date and time range when the participant is available. Use \&quot;00:00\&quot; for both start and end to explicitly mark a date as unavailable. | [optional] 
**only_specific_time_availability** | **bool** | When &#x60;true&#x60;, this participant will ONLY be available at times defined in their &#x60;specific_time_availability&#x60; entries. Their regular &#x60;open_hours&#x60; are ignored.  If the config-level &#x60;availability_rules.only_specific_time_availability&#x60; is &#x60;true&#x60;, this participant-level setting cannot override it to &#x60;false&#x60;.  Setting to &#x60;true&#x60; with an empty &#x60;specific_time_availability&#x60; array results in zero availability for this participant (useful for temporarily disabling someone). | [optional] [default to False]
**timezone** | **str** | The timezone in which the participant is located, as an [IANA-formatted](https://en.wikipedia.org/wiki/Tz_database) string. Nylas uses this when calculating the participant&#39;s open hours, and in email notifications.  If a participant &#x60;open_hours&#x60; block includes its own &#x60;timezone&#x60;, the open-hours timezone overrides this participant timezone for that block. If participant &#x60;open_hours&#x60; doesn&#39;t include a &#x60;timezone&#x60;, Scheduler uses this participant timezone, then &#x60;event_booking.timezone&#x60;. | [optional] 

## Example

```python
from nylas_python_sdk.models.configuration_participants import ConfigurationParticipants

# TODO update the JSON string below
json = "{}"
# create an instance of ConfigurationParticipants from a JSON string
configuration_participants_instance = ConfigurationParticipants.from_json(json)
# print the JSON string representation of the object
print(ConfigurationParticipants.to_json())

# convert the object into a dict
configuration_participants_dict = configuration_participants_instance.to_dict()
# create an instance of ConfigurationParticipants from a dict
configuration_participants_from_dict = ConfigurationParticipants.from_dict(configuration_participants_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


