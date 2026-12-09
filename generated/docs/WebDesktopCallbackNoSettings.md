# WebDesktopCallbackNoSettings


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**platform** | **str** | Platform identifier | [optional] 
**id** | **str** | The callback URI ID. This must be a universally unique ID (UUID). | [optional] 
**url** | **str** | Your project&#39;s callback URI, including the protocol. Nylas accepts HTTP for localhost development _only_. Otherwise, you need to use HTTPS. | [optional] 

## Example

```python
from nylas_python_sdk.models.web_desktop_callback_no_settings import WebDesktopCallbackNoSettings

# TODO update the JSON string below
json = "{}"
# create an instance of WebDesktopCallbackNoSettings from a JSON string
web_desktop_callback_no_settings_instance = WebDesktopCallbackNoSettings.from_json(json)
# print the JSON string representation of the object
print(WebDesktopCallbackNoSettings.to_json())

# convert the object into a dict
web_desktop_callback_no_settings_dict = web_desktop_callback_no_settings_instance.to_dict()
# create an instance of WebDesktopCallbackNoSettings from a dict
web_desktop_callback_no_settings_from_dict = WebDesktopCallbackNoSettings.from_dict(web_desktop_callback_no_settings_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


