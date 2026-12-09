# NotetakerSettingsSummarySettings


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**custom_instructions** | **str** | Custom instructions for the AI summary model. | [optional] 

## Example

```python
from nylas_python_sdk.models.notetaker_settings_summary_settings import NotetakerSettingsSummarySettings

# TODO update the JSON string below
json = "{}"
# create an instance of NotetakerSettingsSummarySettings from a JSON string
notetaker_settings_summary_settings_instance = NotetakerSettingsSummarySettings.from_json(json)
# print the JSON string representation of the object
print(NotetakerSettingsSummarySettings.to_json())

# convert the object into a dict
notetaker_settings_summary_settings_dict = notetaker_settings_summary_settings_instance.to_dict()
# create an instance of NotetakerSettingsSummarySettings from a dict
notetaker_settings_summary_settings_from_dict = NotetakerSettingsSummarySettings.from_dict(notetaker_settings_summary_settings_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


