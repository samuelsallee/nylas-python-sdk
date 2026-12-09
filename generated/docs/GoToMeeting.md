# GoToMeeting

Manually attach GoToMeeting details to the event.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**provider** | **str** | The conferencing provider for the event. | [optional] 
**details** | [**GoToMeetingDetails**](GoToMeetingDetails.md) |  | 

## Example

```python
from nylas_python_sdk.models.go_to_meeting import GoToMeeting

# TODO update the JSON string below
json = "{}"
# create an instance of GoToMeeting from a JSON string
go_to_meeting_instance = GoToMeeting.from_json(json)
# print the JSON string representation of the object
print(GoToMeeting.to_json())

# convert the object into a dict
go_to_meeting_dict = go_to_meeting_instance.to_dict()
# create an instance of GoToMeeting from a dict
go_to_meeting_from_dict = GoToMeeting.from_dict(go_to_meeting_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


