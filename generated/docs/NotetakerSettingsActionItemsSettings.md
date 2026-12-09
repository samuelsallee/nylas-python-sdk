# NotetakerSettingsActionItemsSettings


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**custom_instructions** | **str** | Custom instructions for the AI action items model. | [optional] 

## Example

```python
from nylas_python_sdk.models.notetaker_settings_action_items_settings import NotetakerSettingsActionItemsSettings

# TODO update the JSON string below
json = "{}"
# create an instance of NotetakerSettingsActionItemsSettings from a JSON string
notetaker_settings_action_items_settings_instance = NotetakerSettingsActionItemsSettings.from_json(json)
# print the JSON string representation of the object
print(NotetakerSettingsActionItemsSettings.to_json())

# convert the object into a dict
notetaker_settings_action_items_settings_dict = notetaker_settings_action_items_settings_instance.to_dict()
# create an instance of NotetakerSettingsActionItemsSettings from a dict
notetaker_settings_action_items_settings_from_dict = NotetakerSettingsActionItemsSettings.from_dict(notetaker_settings_action_items_settings_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


