# CalendarCommon

A Calendar object.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**description** | **str** | (Not supported for iCloud or EWS) A brief description of the calendar. | [optional] 
**grant_id** | **str** | The ID of grant for the connected user. | [optional] [readonly] 
**hex_color** | **str** | (Not supported for iCloud or EWS) The background color of the calendar, in hexadecimal format (for example, &#x60;#0099EE&#x60;). When empty, Nylas uses the default background color.  You can set or modify this value using a &#x60;PUT&#x60; request only. | [optional] 
**hex_foreground_color** | **str** | (Google only) The foreground color of the calendar, in hexadecimal format (for example, &#x60;#0099EE&#x60;). When empty, Nylas uses the default foreground color.  You can modify this value using a &#x60;PUT&#x60; request only. | [optional] 
**id** | **str** | A globally unique object identifier for Microsoft accounts. An email address for Google accounts. | [optional] 
**is_owned_by_user** | **bool** | If &#x60;true&#x60;, indicates that the user owns the calendar. This field can&#39;t be modified once set. | [optional] 
**is_primary** | **bool** | If &#x60;true&#x60;, indicates that the calendar is the primary for the grant. | [optional] 
**location** | **str** | (Not supported for iCloud or EWS) The geographic location of the calendar, as free-form text. | [optional] 
**metadata** | **Dict[str, str]** | The metadata associated with the object. For more information, see [Metadata](/docs/reference/api/#metadata). | [optional] 
**name** | **str** | The name of the calendar, up to 254 characters. For Agent Account calendars, the maximum is 100 characters. | [optional] 
**object** | **str** | The type of object. | [optional] 
**owner_email** | **str** | (Microsoft only) The email address of the account that owns the calendar. Use it to tell the grant&#39;s own calendars apart from calendars shared with the grant.  This field is read-only. | [optional] 
**read_only** | **bool** | Set by the provider. If &#x60;true&#x60;, indicates that the calendar is read-only.  If the calendar is read-only, all of its events have &#x60;read_only&#x60; set to &#x60;true&#x60;. This field _cannot_ be modified. | [optional] 
**timezone** | **str** | (Google, Agent Accounts, and virtual calendars only) An [IANA timezone database](https://en.wikipedia.org/wiki/Tz_database) formatted string (for example, &#x60;America/New_York&#x60;). | [optional] 

## Example

```python
from nylas_python_sdk.models.calendar_common import CalendarCommon

# TODO update the JSON string below
json = "{}"
# create an instance of CalendarCommon from a JSON string
calendar_common_instance = CalendarCommon.from_json(json)
# print the JSON string representation of the object
print(CalendarCommon.to_json())

# convert the object into a dict
calendar_common_dict = calendar_common_instance.to_dict()
# create an instance of CalendarCommon from a dict
calendar_common_from_dict = CalendarCommon.from_dict(calendar_common_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


