# IosCallbackwSettings


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**platform** | **str** | Platform identifier | [optional] 
**id** | **str** | The callback URI ID. This must be a universally unique ID (UUID). | [optional] 
**url** | **str** | Your project&#39;s callback URI. This can be HTTPS or a deeplink (for example, &#x60;&lt;package/bundle-name&gt;://&lt;deeplink&gt;&#x60;).  Nylas accepts HTTP for localhost development _only_. Otherwise, you must use HTTPS. | [optional] 
**settings** | [**IosCallbackwSettingsSettings**](IosCallbackwSettingsSettings.md) |  | [optional] 

## Example

```python
from nylas_python_sdk.models.ios_callbackw_settings import IosCallbackwSettings

# TODO update the JSON string below
json = "{}"
# create an instance of IosCallbackwSettings from a JSON string
ios_callbackw_settings_instance = IosCallbackwSettings.from_json(json)
# print the JSON string representation of the object
print(IosCallbackwSettings.to_json())

# convert the object into a dict
ios_callbackw_settings_dict = ios_callbackw_settings_instance.to_dict()
# create an instance of IosCallbackwSettings from a dict
ios_callbackw_settings_from_dict = IosCallbackwSettings.from_dict(ios_callbackw_settings_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


