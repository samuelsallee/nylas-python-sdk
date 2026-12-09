# AndroidCallbackwSettings


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**platform** | **str** | Platform identifier | [optional] 
**id** | **str** | The callback URI ID. This must be a universally unique ID (UUID). | [optional] 
**url** | **str** | Your project&#39;s callback URI. This can be HTTPS or a deeplink (for example, &#x60;&lt;package/bundle-name&gt;://&lt;deeplink&gt;&#x60;).  Nylas accepts HTTP for localhost development _only_. Otherwise, you must use HTTPS. | [optional] 
**settings** | [**AndroidCallbackwSettingsSettings**](AndroidCallbackwSettingsSettings.md) |  | [optional] 

## Example

```python
from nylas_python_sdk.models.android_callbackw_settings import AndroidCallbackwSettings

# TODO update the JSON string below
json = "{}"
# create an instance of AndroidCallbackwSettings from a JSON string
android_callbackw_settings_instance = AndroidCallbackwSettings.from_json(json)
# print the JSON string representation of the object
print(AndroidCallbackwSettings.to_json())

# convert the object into a dict
android_callbackw_settings_dict = android_callbackw_settings_instance.to_dict()
# create an instance of AndroidCallbackwSettings from a dict
android_callbackw_settings_from_dict = AndroidCallbackwSettings.from_dict(android_callbackw_settings_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


