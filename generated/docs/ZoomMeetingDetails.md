# ZoomMeetingDetails

An object that contains Zoom conferencing details.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**url** | **str** | The URL for the Zoom conference. | 
**meeting_code** | **str** | A unique ID associated with the Zoom conference. | [optional] 
**password** | **str** | The password for the Zoom conference, if applicable. | [optional] 

## Example

```python
from nylas_python_sdk.models.zoom_meeting_details import ZoomMeetingDetails

# TODO update the JSON string below
json = "{}"
# create an instance of ZoomMeetingDetails from a JSON string
zoom_meeting_details_instance = ZoomMeetingDetails.from_json(json)
# print the JSON string representation of the object
print(ZoomMeetingDetails.to_json())

# convert the object into a dict
zoom_meeting_details_dict = zoom_meeting_details_instance.to_dict()
# create an instance of ZoomMeetingDetails from a dict
zoom_meeting_details_from_dict = ZoomMeetingDetails.from_dict(zoom_meeting_details_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


