# GroupEventInfo

The group event settings that Scheduler stores for the event. Nylas omits this object for events that aren't group events.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**event_id** | **str** | The ID of the event. | [optional] 
**calendar_id** | **str** | The ID of the calendar that holds the event. | [optional] 
**master_id** | **str** | The ID of the recurring series that the event belongs to. | [optional] 
**config_id** | **str** | The ID of the Configuration object that the group event belongs to. | [optional] 
**capacity** | **int** | The maximum number of attendees allowed in the event. | [optional] 
**type** | **str** | The type of group event. | [optional] 
**booked** | **bool** | Whether the group event is booked. | [optional] 
**finished** | **bool** | Whether the group event is finished. | [optional] 
**participants** | [**List[GroupEventInfoParticipantsInner]**](GroupEventInfoParticipantsInner.md) | The participants that Scheduler stores for the group event. | [optional] 
**snapshot** | **str** | A stored copy of the event object. | [optional] 
**snapshot_expires_at** | **int** | When the stored copy of the event expires, in seconds using the Unix timestamp format. | [optional] 
**rrule** | **List[str]** | An array of &#x60;RRULE&#x60; and &#x60;EXDATE&#x60; strings for a recurring group event. | [optional] 
**exceptions** | **List[str]** | The occurrences of a recurring group event that differ from the series. Each item has the same fields as this object, except &#x60;rrule&#x60; and &#x60;exceptions&#x60;. | [optional] 

## Example

```python
from nylas_python_sdk.models.group_event_info import GroupEventInfo

# TODO update the JSON string below
json = "{}"
# create an instance of GroupEventInfo from a JSON string
group_event_info_instance = GroupEventInfo.from_json(json)
# print the JSON string representation of the object
print(GroupEventInfo.to_json())

# convert the object into a dict
group_event_info_dict = group_event_info_instance.to_dict()
# create an instance of GroupEventInfo from a dict
group_event_info_from_dict = GroupEventInfo.from_dict(group_event_info_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


