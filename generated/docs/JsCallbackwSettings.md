# JsCallbackwSettings


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**platform** | **str** | Platform identifier | [optional] 
**id** | **str** | The callback URI ID. This must be a universally unique ID (UUID). | [optional] 
**url** | **str** | Your project&#39;s callback URI, including the protocol. Nylas accepts HTTP for localhost development _only_. Otherwise, you must use HTTPS. | [optional] 
**settings** | [**JsCallbackwSettingsSettings**](JsCallbackwSettingsSettings.md) |  | [optional] 

## Example

```python
from nylas_python_sdk.models.js_callbackw_settings import JsCallbackwSettings

# TODO update the JSON string below
json = "{}"
# create an instance of JsCallbackwSettings from a JSON string
js_callbackw_settings_instance = JsCallbackwSettings.from_json(json)
# print the JSON string representation of the object
print(JsCallbackwSettings.to_json())

# convert the object into a dict
js_callbackw_settings_dict = js_callbackw_settings_instance.to_dict()
# create an instance of JsCallbackwSettings from a dict
js_callbackw_settings_from_dict = JsCallbackwSettings.from_dict(js_callbackw_settings_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


