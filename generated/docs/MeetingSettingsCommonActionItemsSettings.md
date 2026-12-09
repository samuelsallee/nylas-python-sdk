# MeetingSettingsCommonActionItemsSettings


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**custom_instructions** | **str** | A custom prompt to pass to Nylas&#39; AI model and specify settings for the list of action items it generates. &#x60;action_items&#x60; must be &#x60;true&#x60; to use this field. | [optional] 

## Example

```python
from nylas_python_sdk.models.meeting_settings_common_action_items_settings import MeetingSettingsCommonActionItemsSettings

# TODO update the JSON string below
json = "{}"
# create an instance of MeetingSettingsCommonActionItemsSettings from a JSON string
meeting_settings_common_action_items_settings_instance = MeetingSettingsCommonActionItemsSettings.from_json(json)
# print the JSON string representation of the object
print(MeetingSettingsCommonActionItemsSettings.to_json())

# convert the object into a dict
meeting_settings_common_action_items_settings_dict = meeting_settings_common_action_items_settings_instance.to_dict()
# create an instance of MeetingSettingsCommonActionItemsSettings from a dict
meeting_settings_common_action_items_settings_from_dict = MeetingSettingsCommonActionItemsSettings.from_dict(meeting_settings_common_action_items_settings_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


