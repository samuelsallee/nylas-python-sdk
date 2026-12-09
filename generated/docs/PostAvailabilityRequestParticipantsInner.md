# PostAvailabilityRequestParticipantsInner


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**calendar_ids** | **List[str]** | A list of calendar IDs associated with the participant&#39;s email address. If not defined, Nylas uses the participant&#39;s primary calendar ID. | [optional] 
**email** | **str** | The participant&#39;s email address. The email address must be associated with a valid Nylas grant, and should be unique within its application. | [optional] 
**grant_id** | **str** | The participant&#39;s Nylas grant ID. | [optional] 
**open_hours** | [**List[AvailabilityOpenHours]**](AvailabilityOpenHours.md) | An array of the participant&#39;s open hours. Nylas searches for free time slots within these hours. | [optional] 
**only_specific_time_availability** | **bool** | When &#x60;true&#x60;, Nylas checks availability only against this participant&#39;s &#x60;specific_time_availability&#x60; entries and ignores their regular &#x60;open_hours&#x60;. | [optional] [default to False]
**specific_time_availability** | [**List[AvailabilitySpecificTimeAvailability]**](AvailabilitySpecificTimeAvailability.md) | An array of date and time ranges when the participant is available. Use with &#x60;only_specific_time_availability&#x60; set to &#x60;true&#x60; to restrict availability to only these windows. | [optional] 
**timezone** | **str** | The participant&#39;s time zone as an [IANA-formatted](https://en.wikipedia.org/wiki/Tz_database) string. | [optional] 

## Example

```python
from nylas_python_sdk.models.post_availability_request_participants_inner import PostAvailabilityRequestParticipantsInner

# TODO update the JSON string below
json = "{}"
# create an instance of PostAvailabilityRequestParticipantsInner from a JSON string
post_availability_request_participants_inner_instance = PostAvailabilityRequestParticipantsInner.from_json(json)
# print the JSON string representation of the object
print(PostAvailabilityRequestParticipantsInner.to_json())

# convert the object into a dict
post_availability_request_participants_inner_dict = post_availability_request_participants_inner_instance.to_dict()
# create an instance of PostAvailabilityRequestParticipantsInner from a dict
post_availability_request_participants_inner_from_dict = PostAvailabilityRequestParticipantsInner.from_dict(post_availability_request_participants_inner_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


