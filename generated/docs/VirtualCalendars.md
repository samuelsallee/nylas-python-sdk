# VirtualCalendars

Connector for calendar-only grants with no mailbox. For Nylas-hosted mailboxes and calendars that send invitations, answer RSVPs, and work with Scheduler and the Email API, use the Nylas (Agent Account) connector.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**provider** | **str** | The provider type. For virtual calendars, set to &#x60;virtual-calendar&#x60;. | 

## Example

```python
from nylas_python_sdk.models.virtual_calendars import VirtualCalendars

# TODO update the JSON string below
json = "{}"
# create an instance of VirtualCalendars from a JSON string
virtual_calendars_instance = VirtualCalendars.from_json(json)
# print the JSON string representation of the object
print(VirtualCalendars.to_json())

# convert the object into a dict
virtual_calendars_dict = virtual_calendars_instance.to_dict()
# create an instance of VirtualCalendars from a dict
virtual_calendars_from_dict = VirtualCalendars.from_dict(virtual_calendars_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


