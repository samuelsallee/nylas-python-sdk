# Configuration


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**config_id** | **str** | The unique identifier for the configuration. | [optional] 
**application_id** | **str** | The application ID that owns this configuration. | [optional] 
**scope** | **str** | The scope of a configuration exposed by the public configuration endpoints. Grant configurations carry dispatch_disabled_until and never contribute settings. &#x60;custom_key&#x60; configurations hold settings that were sent inline when a Notetaker was created. Calendar and recurring-series configurations are managed through sync endpoints and are not included in the public configuration list. | [optional] 
**display_name** | **str** | A human-readable name for this configuration. | [optional] 
**notetaker_settings** | [**NotetakerSettings**](NotetakerSettings.md) |  | [optional] 
**deduplication_policy** | **str** | Controls whether Notetakers governed by this configuration participate in deduplication. &#x60;active&#x60; and &#x60;inactive&#x60; are available on application and workspace configurations. &#x60;inherit&#x60; and &#x60;disable&#x60; are available on calendar, event, and per-notetaker configurations. | [optional] 
**dispatch_disabled_until** | **datetime** | An RFC 3339 timestamp that suppresses Notetaker dispatch while it&#39;s in the future. While suppression is active, Nylas rejects immediate join requests and doesn&#39;t dispatch scheduled Notetakers governed by this configuration. &#x60;null&#x60; means dispatch is enabled; a past timestamp means the suppression has expired. Only application, workspace, and grant configurations accept this field. See [Pause Notetaker dispatch](/docs/v3/notetaker/dispatch-suppression/). | [optional] 
**version** | **int** | The version number, incremented on each update. | [optional] 
**created_at** | **int** | When the configuration was created, in Unix timestamp seconds. | [optional] 
**updated_at** | **int** | When the configuration was last updated, in Unix timestamp seconds. | [optional] 

## Example

```python
from nylas_python_sdk.models.configuration import Configuration

# TODO update the JSON string below
json = "{}"
# create an instance of Configuration from a JSON string
configuration_instance = Configuration.from_json(json)
# print the JSON string representation of the object
print(Configuration.to_json())

# convert the object into a dict
configuration_dict = configuration_instance.to_dict()
# create an instance of Configuration from a dict
configuration_from_dict = Configuration.from_dict(configuration_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


