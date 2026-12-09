# ValidateTimeSlotRequest


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**calendar_id** | **str** | ID of the calendar to access. | 
**end_time** | **int** | The end time of the time slot, in seconds using the Unix timestamp format. Nylas compares this to the event&#39;s current end time to detect whether it was rescheduled. | 
**event_id** | **str** | ID of the event to validate. | 
**master_id** | **str** | The master event ID. Required when working with recurring events. | [optional] 
**start_time** | **int** | The start time of the time slot, in seconds using the Unix timestamp format. Nylas compares this to the event&#39;s current start time to detect whether it was rescheduled. | 

## Example

```python
from nylas_python_sdk.models.validate_time_slot_request import ValidateTimeSlotRequest

# TODO update the JSON string below
json = "{}"
# create an instance of ValidateTimeSlotRequest from a JSON string
validate_time_slot_request_instance = ValidateTimeSlotRequest.from_json(json)
# print the JSON string representation of the object
print(ValidateTimeSlotRequest.to_json())

# convert the object into a dict
validate_time_slot_request_dict = validate_time_slot_request_instance.to_dict()
# create an instance of ValidateTimeSlotRequest from a dict
validate_time_slot_request_from_dict = ValidateTimeSlotRequest.from_dict(validate_time_slot_request_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


