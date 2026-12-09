# ZoomMeeting

Manually attach Zoom Meeting details to the event.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**provider** | **str** | The conferencing provider for the event. | [optional] 
**details** | [**ZoomMeetingDetails**](ZoomMeetingDetails.md) |  | 

## Example

```python
from nylas_python_sdk.models.zoom_meeting import ZoomMeeting

# TODO update the JSON string below
json = "{}"
# create an instance of ZoomMeeting from a JSON string
zoom_meeting_instance = ZoomMeeting.from_json(json)
# print the JSON string representation of the object
print(ZoomMeeting.to_json())

# convert the object into a dict
zoom_meeting_dict = zoom_meeting_instance.to_dict()
# create an instance of ZoomMeeting from a dict
zoom_meeting_from_dict = ZoomMeeting.from_dict(zoom_meeting_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


