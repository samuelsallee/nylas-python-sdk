# ZoomMeetingsSettings

A list of settings required by Zoom.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**refresh_token** | **str** | The &#x60;refresh_token&#x60; from the Zoom &#x60;code&#x60; exchange flow. | [optional] 

## Example

```python
from nylas_python_sdk.models.zoom_meetings_settings import ZoomMeetingsSettings

# TODO update the JSON string below
json = "{}"
# create an instance of ZoomMeetingsSettings from a JSON string
zoom_meetings_settings_instance = ZoomMeetingsSettings.from_json(json)
# print the JSON string representation of the object
print(ZoomMeetingsSettings.to_json())

# convert the object into a dict
zoom_meetings_settings_dict = zoom_meetings_settings_instance.to_dict()
# create an instance of ZoomMeetingsSettings from a dict
zoom_meetings_settings_from_dict = ZoomMeetingsSettings.from_dict(zoom_meetings_settings_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


