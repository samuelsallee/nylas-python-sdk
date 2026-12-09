# CalendarSync

Notetaker settings for a calendar. Choose exactly one of the following modes to declare *what* Notetaker should do; combining them returns a validation error:  - **`notetaker_settings`** (preferred) — inline flat settings using the configuration system. - **`config_id`** — reference an existing application or workspace configuration. - **`autocreate`** — create Notetakers for matching events using the inherited   configuration. - **`name` + `meeting_settings`** (⚠️ deprecated) — legacy nested settings.  `rules` is optional and declares *which* events Notetaker should join. You can combine `rules` with `notetaker_settings` or with the legacy `meeting_settings` mode.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**notetaker_settings** | [**NotetakerSettings**](NotetakerSettings.md) |  | [optional] 
**config_id** | **str** | The ID of an application or workspace [Notetaker configuration](/docs/v3/notetaker/configurations/) to apply to this calendar. Mutually exclusive with &#x60;notetaker_settings&#x60;, &#x60;autocreate&#x60;, and the legacy &#x60;name&#x60; and &#x60;meeting_settings&#x60; fields. | [optional] 
**autocreate** | **bool** | When &#x60;true&#x60;, Nylas creates Notetakers for matching events on this calendar using settings resolved from the configuration hierarchy (default → application → workspace → calendar). Mutually exclusive with &#x60;notetaker_settings&#x60;, &#x60;config_id&#x60;, and the legacy &#x60;name&#x60; and &#x60;meeting_settings&#x60; fields. | [optional] 
**deduplication_policy** | **str** | Controls whether Notetakers created from this calendar participate in [deduplication](/docs/v3/notetaker/deduplication/).  - &#x60;inherit&#x60;: Use the deduplication policy resolved from the configuration hierarchy. - &#x60;disable&#x60;: Opt this calendar out of deduplication entirely. | [optional] 
**meeting_settings** | [**MeetingSettings**](MeetingSettings.md) | **Deprecated.** Use &#x60;notetaker_settings&#x60; instead. Cannot be used together with &#x60;notetaker_settings&#x60;, &#x60;config_id&#x60;, or &#x60;autocreate&#x60;. | [optional] 
**name** | **str** | **Deprecated.** Use &#x60;notetaker_settings.name&#x60; instead. Only valid with the legacy &#x60;meeting_settings&#x60; mode. | [optional] [default to 'Nylas Notetaker']
**rules** | [**CalendarSyncRules**](CalendarSyncRules.md) |  | [optional] 

## Example

```python
from nylas_python_sdk.models.calendar_sync import CalendarSync

# TODO update the JSON string below
json = "{}"
# create an instance of CalendarSync from a JSON string
calendar_sync_instance = CalendarSync.from_json(json)
# print the JSON string representation of the object
print(CalendarSync.to_json())

# convert the object into a dict
calendar_sync_dict = calendar_sync_instance.to_dict()
# create an instance of CalendarSync from a dict
calendar_sync_from_dict = CalendarSync.from_dict(calendar_sync_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


