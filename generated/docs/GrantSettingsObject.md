# GrantSettingsObject

The grant's public settings. Each key is the setting name, the same as in the path. A setting that isn't set is `null`.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**synced_calendars** | **List[str]** | The calendars that Nylas syncs and sends &#x60;calendar.*&#x60; and &#x60;event.*&#x60; notifications for on this grant, as provider calendar IDs. &#x60;null&#x60; when the grant has no list, which means the **Subscribe to primary calendars only** setting in the Dashboard applies. For how the two interact, see [Sync and notify for specific calendars](/docs/v3/calendar/#sync-and-notify-for-specific-calendars). | [optional] 

## Example

```python
from nylas_python_sdk.models.grant_settings_object import GrantSettingsObject

# TODO update the JSON string below
json = "{}"
# create an instance of GrantSettingsObject from a JSON string
grant_settings_object_instance = GrantSettingsObject.from_json(json)
# print the JSON string representation of the object
print(GrantSettingsObject.to_json())

# convert the object into a dict
grant_settings_object_dict = grant_settings_object_instance.to_dict()
# create an instance of GrantSettingsObject from a dict
grant_settings_object_from_dict = GrantSettingsObject.from_dict(grant_settings_object_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


