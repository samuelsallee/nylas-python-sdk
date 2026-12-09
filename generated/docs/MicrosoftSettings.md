# MicrosoftSettings

Your Azure provider auth app credentials and settings, as stored in Entra ID.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**client_id** | **str** | The Azure auth app&#39;s client ID. | 
**client_secret** | **str** | The Azure auth app&#39;s client secret. | 
**tenant** | **str** | Microsoft tenant ID. | [optional] 

## Example

```python
from nylas_python_sdk.models.microsoft_settings import MicrosoftSettings

# TODO update the JSON string below
json = "{}"
# create an instance of MicrosoftSettings from a JSON string
microsoft_settings_instance = MicrosoftSettings.from_json(json)
# print the JSON string representation of the object
print(MicrosoftSettings.to_json())

# convert the object into a dict
microsoft_settings_dict = microsoft_settings_instance.to_dict()
# create an instance of MicrosoftSettings from a dict
microsoft_settings_from_dict = MicrosoftSettings.from_dict(microsoft_settings_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


