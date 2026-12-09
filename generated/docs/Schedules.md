# Schedules


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**schedule_id** | **str** | The ID of the scheduled message. | 
**status** | [**SchedulesStatus**](SchedulesStatus.md) |  | 
**close_time** | **int** | The time that the schedule closed because the message was sent, failed to send, or was canceled, in seconds using the Unix timestamp format. | [optional] 

## Example

```python
from nylas_python_sdk.models.schedules import Schedules

# TODO update the JSON string below
json = "{}"
# create an instance of Schedules from a JSON string
schedules_instance = Schedules.from_json(json)
# print the JSON string representation of the object
print(Schedules.to_json())

# convert the object into a dict
schedules_dict = schedules_instance.to_dict()
# create an instance of Schedules from a dict
schedules_from_dict = Schedules.from_dict(schedules_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


