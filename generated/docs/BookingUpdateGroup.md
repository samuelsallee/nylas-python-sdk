# BookingUpdateGroup


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**calendar_id** | **str** | The ID of the calendar to access. | 
**end_time** | **int** | The event&#39;s end time, in seconds using the Unix timestamp format.\\ | 
**event_id** | **str** | The ID of the event to update. | 
**master_id** | **str** | (Recurring group events only, required) The ID of the recurring series that the occurrence in &#x60;event_id&#x60; belongs to. Use the &#x60;master_id&#x60; from the same time slot as &#x60;event_id&#x60;. | [optional] 
**start_time** | **int** | The event&#39;s start time, in seconds using the Unix timestamp format. | 

## Example

```python
from nylas_python_sdk.models.booking_update_group import BookingUpdateGroup

# TODO update the JSON string below
json = "{}"
# create an instance of BookingUpdateGroup from a JSON string
booking_update_group_instance = BookingUpdateGroup.from_json(json)
# print the JSON string representation of the object
print(BookingUpdateGroup.to_json())

# convert the object into a dict
booking_update_group_dict = booking_update_group_instance.to_dict()
# create an instance of BookingUpdateGroup from a dict
booking_update_group_from_dict = BookingUpdateGroup.from_dict(booking_update_group_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


