# EventParticipantsCreateUpdate


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**comment** | **str** | A note or comment about the participant (for example, their nickname). If the participant&#39;s email address is missing, this field is also missing. | [optional] 
**email** | **str** | The participant&#39;s email address. For Microsoft Graph, this field can be missing. | 
**name** | **str** | The participant&#39;s full name. | [optional] 
**phone_number** | **str** | The participant&#39;s phone number. If the participant&#39;s email address is missing, this field is also missing. | [optional] 

## Example

```python
from nylas_python_sdk.models.event_participants_create_update import EventParticipantsCreateUpdate

# TODO update the JSON string below
json = "{}"
# create an instance of EventParticipantsCreateUpdate from a JSON string
event_participants_create_update_instance = EventParticipantsCreateUpdate.from_json(json)
# print the JSON string representation of the object
print(EventParticipantsCreateUpdate.to_json())

# convert the object into a dict
event_participants_create_update_dict = event_participants_create_update_instance.to_dict()
# create an instance of EventParticipantsCreateUpdate from a dict
event_participants_create_update_from_dict = EventParticipantsCreateUpdate.from_dict(event_participants_create_update_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


