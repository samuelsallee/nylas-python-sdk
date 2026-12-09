# ConfigurationParticipantsBooking

The booking data for the participant. If omitted, the participant is not included in the booked event. At least one participant must have booking data.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**calendar_id** | **str** | The calendar ID that the event is created in.  For an [Agent Account](/docs/v3/scheduler/agent-accounts/) participant, set this to &#x60;primary&#x60; or the Agent Account&#39;s email address. Scheduler creates booking events on an Agent Account&#39;s primary calendar only. | 

## Example

```python
from nylas_python_sdk.models.configuration_participants_booking import ConfigurationParticipantsBooking

# TODO update the JSON string below
json = "{}"
# create an instance of ConfigurationParticipantsBooking from a JSON string
configuration_participants_booking_instance = ConfigurationParticipantsBooking.from_json(json)
# print the JSON string representation of the object
print(ConfigurationParticipantsBooking.to_json())

# convert the object into a dict
configuration_participants_booking_dict = configuration_participants_booking_instance.to_dict()
# create an instance of ConfigurationParticipantsBooking from a dict
configuration_participants_booking_from_dict = ConfigurationParticipantsBooking.from_dict(configuration_participants_booking_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


