# InlineObject74AllOfData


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
**history** | [**List[InlineObject74AllOfDataAllOfHistoryInner]**](InlineObject74AllOfDataAllOfHistoryInner.md) | The version history of the configuration, newest version first. Returned only when the request includes &#x60;include&#x3D;history&#x60;. | [optional] 

## Example

```python
from nylas_python_sdk.models.inline_object74_all_of_data import InlineObject74AllOfData

# TODO update the JSON string below
json = "{}"
# create an instance of InlineObject74AllOfData from a JSON string
inline_object74_all_of_data_instance = InlineObject74AllOfData.from_json(json)
# print the JSON string representation of the object
print(InlineObject74AllOfData.to_json())

# convert the object into a dict
inline_object74_all_of_data_dict = inline_object74_all_of_data_instance.to_dict()
# create an instance of InlineObject74AllOfData from a dict
inline_object74_all_of_data_from_dict = InlineObject74AllOfData.from_dict(inline_object74_all_of_data_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


