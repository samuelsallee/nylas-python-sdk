# EventParticipantsInner


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**comment** | **str** | A note or comment about the participant (for example, their nickname). | [optional] 
**email** | **str** | The participant&#39;s email address. For Microsoft Graph, this field can be missing. | [optional] 
**name** | **str** | The participant&#39;s name. | [optional] 
**phone_number** | **str** | The participant&#39;s phone number. | [optional] 
**status** | **str** | The participant&#39;s RSVP status. | [optional] [default to 'noreply']

## Example

```python
from nylas_python_sdk.models.event_participants_inner import EventParticipantsInner

# TODO update the JSON string below
json = "{}"
# create an instance of EventParticipantsInner from a JSON string
event_participants_inner_instance = EventParticipantsInner.from_json(json)
# print the JSON string representation of the object
print(EventParticipantsInner.to_json())

# convert the object into a dict
event_participants_inner_dict = event_participants_inner_instance.to_dict()
# create an instance of EventParticipantsInner from a dict
event_participants_inner_from_dict = EventParticipantsInner.from_dict(event_participants_inner_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


