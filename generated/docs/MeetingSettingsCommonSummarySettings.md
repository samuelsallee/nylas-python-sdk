# MeetingSettingsCommonSummarySettings


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**custom_instructions** | **str** | A custom prompt to pass to Nylas&#39; AI model and specify settings for the summary it generates. &#x60;summary&#x60; must be &#x60;true&#x60; to use this field. | [optional] 

## Example

```python
from nylas_python_sdk.models.meeting_settings_common_summary_settings import MeetingSettingsCommonSummarySettings

# TODO update the JSON string below
json = "{}"
# create an instance of MeetingSettingsCommonSummarySettings from a JSON string
meeting_settings_common_summary_settings_instance = MeetingSettingsCommonSummarySettings.from_json(json)
# print the JSON string representation of the object
print(MeetingSettingsCommonSummarySettings.to_json())

# convert the object into a dict
meeting_settings_common_summary_settings_dict = meeting_settings_common_summary_settings_instance.to_dict()
# create an instance of MeetingSettingsCommonSummarySettings from a dict
meeting_settings_common_summary_settings_from_dict = MeetingSettingsCommonSummarySettings.from_dict(meeting_settings_common_summary_settings_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


