# SchedulesStatus

The status of the specified scheduled message.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**code** | **str** | The status code which describes the state of the specified scheduled message. | [optional] 
**description** | **str** | A description of the status of the specified scheduled message. | [optional] 
**reason** | **str** | The reason the schedule failed or was canceled, when one is available. | [optional] 

## Example

```python
from nylas_python_sdk.models.schedules_status import SchedulesStatus

# TODO update the JSON string below
json = "{}"
# create an instance of SchedulesStatus from a JSON string
schedules_status_instance = SchedulesStatus.from_json(json)
# print the JSON string representation of the object
print(SchedulesStatus.to_json())

# convert the object into a dict
schedules_status_dict = schedules_status_instance.to_dict()
# create an instance of SchedulesStatus from a dict
schedules_status_from_dict = SchedulesStatus.from_dict(schedules_status_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


