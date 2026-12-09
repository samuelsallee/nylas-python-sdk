# UpdateNotetakerConfigRequest


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**display_name** | **str** | A human-readable name to identify this configuration. | [optional] 
**notetaker_settings** | [**NotetakerSettings**](NotetakerSettings.md) | Updates local settings overrides. Omitted fields remain unchanged; a field set to null removes its local override so it inherits again. Set the whole notetaker_settings object to null to clear all local settings overrides. | [optional] 
**deduplication_policy** | **str** | Controls deduplication for this application or workspace configuration. | [optional] 
**dispatch_disabled_until** | **datetime** | An RFC 3339 timestamp that suppresses Notetaker dispatch while it&#39;s in the future. Accepted on application, workspace, and grant configurations. Omit the field to leave the current value unchanged; send &#x60;null&#x60; to clear the suppression and resume dispatch. See [Pause Notetaker dispatch](/docs/v3/notetaker/dispatch-suppression/). | [optional] 

## Example

```python
from nylas_python_sdk.models.update_notetaker_config_request import UpdateNotetakerConfigRequest

# TODO update the JSON string below
json = "{}"
# create an instance of UpdateNotetakerConfigRequest from a JSON string
update_notetaker_config_request_instance = UpdateNotetakerConfigRequest.from_json(json)
# print the JSON string representation of the object
print(UpdateNotetakerConfigRequest.to_json())

# convert the object into a dict
update_notetaker_config_request_dict = update_notetaker_config_request_instance.to_dict()
# create an instance of UpdateNotetakerConfigRequest from a dict
update_notetaker_config_request_from_dict = UpdateNotetakerConfigRequest.from_dict(update_notetaker_config_request_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


