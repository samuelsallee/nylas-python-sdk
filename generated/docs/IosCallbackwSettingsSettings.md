# IosCallbackwSettingsSettings

Additional platform settings and configurations for the iOS callback URI.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**bundle_id** | **str** | The &#x60;bundle_id&#x60; (Bundle Identifier) is a unique identifier for an iOS app. It&#39;s set in the Xcode project and follows a reverse domain name style. | 
**app_store_id** | **str** | Unique identifier for your app on the Apple App Store, as a string of digits. This ID is assigned to your app when you submit it to the App Store and it is approved. | [optional] 
**team_id** | **str** | Unique identifier for your Apple Developer Account or team. | [optional] 

## Example

```python
from nylas_python_sdk.models.ios_callbackw_settings_settings import IosCallbackwSettingsSettings

# TODO update the JSON string below
json = "{}"
# create an instance of IosCallbackwSettingsSettings from a JSON string
ios_callbackw_settings_settings_instance = IosCallbackwSettingsSettings.from_json(json)
# print the JSON string representation of the object
print(IosCallbackwSettingsSettings.to_json())

# convert the object into a dict
ios_callbackw_settings_settings_dict = ios_callbackw_settings_settings_instance.to_dict()
# create an instance of IosCallbackwSettingsSettings from a dict
ios_callbackw_settings_settings_from_dict = IosCallbackwSettingsSettings.from_dict(ios_callbackw_settings_settings_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


