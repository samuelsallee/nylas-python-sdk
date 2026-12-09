# VirtualCalendarSettings

A list of settings required by Nylas.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**email** | **str** | The virtual account identifier. This can be any arbitrary string — it doesn&#39;t have to be in email address format. | [optional] 

## Example

```python
from nylas_python_sdk.models.virtual_calendar_settings import VirtualCalendarSettings

# TODO update the JSON string below
json = "{}"
# create an instance of VirtualCalendarSettings from a JSON string
virtual_calendar_settings_instance = VirtualCalendarSettings.from_json(json)
# print the JSON string representation of the object
print(VirtualCalendarSettings.to_json())

# convert the object into a dict
virtual_calendar_settings_dict = virtual_calendar_settings_instance.to_dict()
# create an instance of VirtualCalendarSettings from a dict
virtual_calendar_settings_from_dict = VirtualCalendarSettings.from_dict(virtual_calendar_settings_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


