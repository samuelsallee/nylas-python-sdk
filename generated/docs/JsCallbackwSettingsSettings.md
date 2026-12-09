# JsCallbackwSettingsSettings

Additional platform settings and configurations for the Javascript callback URI.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**origin** | **str** | The &#x60;origin&#x60; is the base URL from which your project or app is served. It is required because it&#39;s a critical part of defining your app&#39;s trust boundaries to prevent cross-origin issues. Set this when you set up OAuth redirect URIs and other security settings. | 

## Example

```python
from nylas_python_sdk.models.js_callbackw_settings_settings import JsCallbackwSettingsSettings

# TODO update the JSON string below
json = "{}"
# create an instance of JsCallbackwSettingsSettings from a JSON string
js_callbackw_settings_settings_instance = JsCallbackwSettingsSettings.from_json(json)
# print the JSON string representation of the object
print(JsCallbackwSettingsSettings.to_json())

# convert the object into a dict
js_callbackw_settings_settings_dict = js_callbackw_settings_settings_instance.to_dict()
# create an instance of JsCallbackwSettingsSettings from a dict
js_callbackw_settings_settings_from_dict = JsCallbackwSettingsSettings.from_dict(js_callbackw_settings_settings_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


