# AvailabilityTimeSlot


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**emails** | **List[str]** | A list of participant email addresses for this time slot. This field may be &#x60;null&#x60;. Treat &#x60;null&#x60; the same as an empty array. | [optional] 
**start_time** | **int** | The start of a time slot, in seconds using the Unix timestamp format. | [optional] 
**end_time** | **int** | The end of a time slot, in seconds using the Unix timestamp format. | [optional] 
**event_id** | **str** | (Group Events Only). The event ID of the group event | [optional] 
**master_id** | **str** | (Group Events Only). The master ID of the recurring group event. Only returned for occurrences of a recurring group event. | [optional] 
**calendar_id** | **str** | (Group Events Only). The calendar ID of the group event | [optional] 
**capacity** | **int** | (Group Events Only). The number of spots still available in the group event for this time slot. This is the event&#39;s capacity minus the guests who have already booked it. | [optional] 

## Example

```python
from nylas_python_sdk.models.availability_time_slot import AvailabilityTimeSlot

# TODO update the JSON string below
json = "{}"
# create an instance of AvailabilityTimeSlot from a JSON string
availability_time_slot_instance = AvailabilityTimeSlot.from_json(json)
# print the JSON string representation of the object
print(AvailabilityTimeSlot.to_json())

# convert the object into a dict
availability_time_slot_dict = availability_time_slot_instance.to_dict()
# create an instance of AvailabilityTimeSlot from a dict
availability_time_slot_from_dict = AvailabilityTimeSlot.from_dict(availability_time_slot_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


