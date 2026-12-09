# CreateGroupEventRequestParticipantsInner


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**name** | **str** | The participant&#39;s name. | [optional] 
**email** | **str** | The participant&#39;s email address. | 
**is_organizer** | **bool** | When &#x60;true&#x60;, indicates that the participant is the organizer for the event. | [optional] 

## Example

```python
from nylas_python_sdk.models.create_group_event_request_participants_inner import CreateGroupEventRequestParticipantsInner

# TODO update the JSON string below
json = "{}"
# create an instance of CreateGroupEventRequestParticipantsInner from a JSON string
create_group_event_request_participants_inner_instance = CreateGroupEventRequestParticipantsInner.from_json(json)
# print the JSON string representation of the object
print(CreateGroupEventRequestParticipantsInner.to_json())

# convert the object into a dict
create_group_event_request_participants_inner_dict = create_group_event_request_participants_inner_instance.to_dict()
# create an instance of CreateGroupEventRequestParticipantsInner from a dict
create_group_event_request_participants_inner_from_dict = CreateGroupEventRequestParticipantsInner.from_dict(create_group_event_request_participants_inner_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


