# GoToMeetingDetails

An object that contains GoToMeeting conferencing details.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**url** | **str** | The URL for the GoToMeeting conference. | 
**meeting_code** | **str** | A unique ID associated with the GoToMeeting conference. | [optional] 
**password** | **str** | The password for the GoToMeeting conference, if applicable. | [optional] 
**phone** | **List[str]** | The phone number associated with the GoToMeeting conference. | [optional] 

## Example

```python
from nylas_python_sdk.models.go_to_meeting_details import GoToMeetingDetails

# TODO update the JSON string below
json = "{}"
# create an instance of GoToMeetingDetails from a JSON string
go_to_meeting_details_instance = GoToMeetingDetails.from_json(json)
# print the JSON string representation of the object
print(GoToMeetingDetails.to_json())

# convert the object into a dict
go_to_meeting_details_dict = go_to_meeting_details_instance.to_dict()
# create an instance of GoToMeetingDetails from a dict
go_to_meeting_details_from_dict = GoToMeetingDetails.from_dict(go_to_meeting_details_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


