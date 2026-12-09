# ZoomSettings

Zoom provider credentials and settings. You can copy them from your [Zoom App](https://developers.zoom.us/docs/zoom-apps/) in [Zoom Developer Platform](https://developers.zoom.us/docs/). The Zoom Nylas connector does not support default scopes, so do not include them in the connector request.  However, you must configure the required [granular scopes](https://developers.zoom.us/docs/integrations/oauth-scopes-granular/) directly on your Zoom OAuth app. To use Zoom conferencing with Nylas events, your Zoom app needs: `meeting:write:meeting` (create), `meeting:update:meeting` (update), and `meeting:delete:meeting` (delete).

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**client_id** | **str** | The Zoom app&#39;s client ID. | 
**client_secret** | **str** | The Zoom app&#39;s client secret. | 

## Example

```python
from nylas_python_sdk.models.zoom_settings import ZoomSettings

# TODO update the JSON string below
json = "{}"
# create an instance of ZoomSettings from a JSON string
zoom_settings_instance = ZoomSettings.from_json(json)
# print the JSON string representation of the object
print(ZoomSettings.to_json())

# convert the object into a dict
zoom_settings_dict = zoom_settings_instance.to_dict()
# create an instance of ZoomSettings from a dict
zoom_settings_from_dict = ZoomSettings.from_dict(zoom_settings_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


