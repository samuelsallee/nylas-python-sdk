# PostAvailabilityRequest


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**availability_rules** | [**AvailabilityRules**](AvailabilityRules.md) |  | [optional] 
**duration_minutes** | **int** | The duration of each time slot, in minutes. The duration must be a multiple of 5 minutes. | 
**end_time** | **int** | The end of the time slot that Nylas checks availability for, in seconds using the Unix timestamp format. The time must be a multiple of 5 minutes, and no more than 732 days after &#x60;start_time&#x60;. | 
**interval_minutes** | **int** | Nylas generates a time slot every &#x60;interval_minutes&#x60; (for example, every 30 minutes) and returns only slots when all participants are free. The interval must be a multiple of 5 minutes. Defaults to the value of &#x60;duration_minutes&#x60;. | [optional] 
**participants** | [**List[PostAvailabilityRequestParticipantsInner]**](PostAvailabilityRequestParticipantsInner.md) | A list of participants to get availability information for. You can include up to 100 participants and up to 100 calendars in total across all participants. A participant with no &#x60;calendar_ids&#x60; counts as one calendar. | 
**round_to** | **int** | Nylas rounds each time slot to the nearest &#x60;round_to&#x60; value. For example, if a time slot starts at 9:05a.m. and &#x60;round_to&#x60; is set to &#x60;15&#x60;, Nylas rounds it to 9:15a.m. The round to value must be a multiple of 5 minutes, from &#x60;5&#x60; to &#x60;60&#x60;. | [optional] [default to 15]
**start_time** | **int** | The beginning of the time slot that Nylas checks availability for, in seconds using the Unix timestamp format. The time must be a multiple of 5 minutes. | 

## Example

```python
from nylas_python_sdk.models.post_availability_request import PostAvailabilityRequest

# TODO update the JSON string below
json = "{}"
# create an instance of PostAvailabilityRequest from a JSON string
post_availability_request_instance = PostAvailabilityRequest.from_json(json)
# print the JSON string representation of the object
print(PostAvailabilityRequest.to_json())

# convert the object into a dict
post_availability_request_dict = post_availability_request_instance.to_dict()
# create an instance of PostAvailabilityRequest from a dict
post_availability_request_from_dict = PostAvailabilityRequest.from_dict(post_availability_request_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


