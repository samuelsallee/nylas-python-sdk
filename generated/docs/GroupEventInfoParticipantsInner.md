# GroupEventInfoParticipantsInner


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**email** | **str** | The participant&#39;s email address. | [optional] 
**is_organizer** | **bool** | When &#x60;true&#x60;, the participant is the event organizer. | [optional] 
**name** | **str** | The participant&#39;s name. | [optional] 

## Example

```python
from nylas_python_sdk.models.group_event_info_participants_inner import GroupEventInfoParticipantsInner

# TODO update the JSON string below
json = "{}"
# create an instance of GroupEventInfoParticipantsInner from a JSON string
group_event_info_participants_inner_instance = GroupEventInfoParticipantsInner.from_json(json)
# print the JSON string representation of the object
print(GroupEventInfoParticipantsInner.to_json())

# convert the object into a dict
group_event_info_participants_inner_dict = group_event_info_participants_inner_instance.to_dict()
# create an instance of GroupEventInfoParticipantsInner from a dict
group_event_info_participants_inner_from_dict = GroupEventInfoParticipantsInner.from_dict(group_event_info_participants_inner_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


