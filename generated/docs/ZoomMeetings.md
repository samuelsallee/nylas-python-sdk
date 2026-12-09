# ZoomMeetings

Create a Zoom Meetings grant from an OAuth refresh token.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**provider** | **str** | The user&#39;s OAuth provider (in this case, &#x60;zoom&#x60;). | 
**settings** | [**ZoomMeetingsSettings**](ZoomMeetingsSettings.md) |  | 

## Example

```python
from nylas_python_sdk.models.zoom_meetings import ZoomMeetings

# TODO update the JSON string below
json = "{}"
# create an instance of ZoomMeetings from a JSON string
zoom_meetings_instance = ZoomMeetings.from_json(json)
# print the JSON string representation of the object
print(ZoomMeetings.to_json())

# convert the object into a dict
zoom_meetings_dict = zoom_meetings_instance.to_dict()
# create an instance of ZoomMeetings from a dict
zoom_meetings_from_dict = ZoomMeetings.from_dict(zoom_meetings_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


