# VirtualCalendar

Creates a calendar-only grant with no mailbox. For a Nylas-hosted calendar that also sends invitations, answers RSVPs, and works with Scheduler and the Email API, use the Nylas (Agent Account) variant with `provider` set to `nylas`.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**provider** | **str** | The account&#39;s provider. | 
**settings** | [**VirtualCalendarSettings**](VirtualCalendarSettings.md) |  | 
**state** | **str** | An optional state value that Nylas returns to your project when the authentication flow completes. If you include the &#x60;state&#x60;, Nylas returns the unmodified value to your project. You can use this for verification, or to track information about the account.  For more information about the &#x60;state&#x60; parameter, see the [OAuth 2.0 specification](https://datatracker.ietf.org/doc/html/rfc6749) or the [official OAuth 2.0 documentation](https://www.oauth.com/oauth2-servers/authorization/the-authorization-request/). | [optional] 

## Example

```python
from nylas_python_sdk.models.virtual_calendar import VirtualCalendar

# TODO update the JSON string below
json = "{}"
# create an instance of VirtualCalendar from a JSON string
virtual_calendar_instance = VirtualCalendar.from_json(json)
# print the JSON string representation of the object
print(VirtualCalendar.to_json())

# convert the object into a dict
virtual_calendar_dict = virtual_calendar_instance.to_dict()
# create an instance of VirtualCalendar from a dict
virtual_calendar_from_dict = VirtualCalendar.from_dict(virtual_calendar_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


