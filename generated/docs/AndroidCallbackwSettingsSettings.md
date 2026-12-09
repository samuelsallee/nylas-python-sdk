# AndroidCallbackwSettingsSettings

Additional platform settings and configurations for the Android callback URI.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**package_name** | **str** | Find your app&#39;s Package Name in the Android Manifest. It&#39;s a unique identifier that distinguishes your app on the Google Play Store and on the device. It follows a reverse domain name notation, such as &#x60;com.example.myapp&#x60;. | 
**sha1_certificate_fingerprint** | **str** | A SHA-1 hash of the app&#39;s signing certificate. This ensures that only the _signed_ version of your app can use the redirect URI. | 

## Example

```python
from nylas_python_sdk.models.android_callbackw_settings_settings import AndroidCallbackwSettingsSettings

# TODO update the JSON string below
json = "{}"
# create an instance of AndroidCallbackwSettingsSettings from a JSON string
android_callbackw_settings_settings_instance = AndroidCallbackwSettingsSettings.from_json(json)
# print the JSON string representation of the object
print(AndroidCallbackwSettingsSettings.to_json())

# convert the object into a dict
android_callbackw_settings_settings_dict = android_callbackw_settings_settings_instance.to_dict()
# create an instance of AndroidCallbackwSettingsSettings from a dict
android_callbackw_settings_settings_from_dict = AndroidCallbackwSettingsSettings.from_dict(android_callbackw_settings_settings_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


