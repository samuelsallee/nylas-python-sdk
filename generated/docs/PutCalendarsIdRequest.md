# PutCalendarsIdRequest


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**description** | **str** | (Not supported for iCloud or EWS) A brief description of the calendar. | [optional] 
**hex_color** | **str** | (Not supported for iCloud or EWS) The background color of the calendar, in hexadecimal format (for example, &#x60;#0099EE&#x60;). When empty, Nylas uses the default background color.  You can set or modify this value using a &#x60;PUT&#x60; request only. | [optional] 
**hex_foreground_color** | **str** | (Google only) The foreground color of the calendar, in hexadecimal format (for example, &#x60;#0099EE&#x60;). When empty, Nylas uses the default foreground color.  You can modify this value using a &#x60;PUT&#x60; request only. | [optional] 
**location** | **str** | (Not supported for iCloud or EWS) The geographic location of the calendar, as free-form text. | [optional] 
**metadata** | **Dict[str, str]** | The metadata associated with the object. For more information, see [Metadata](/docs/reference/api/#metadata). | [optional] 
**name** | **str** | The name of the calendar, up to 254 characters. For Agent Account calendars, the maximum is 100 characters.  Microsoft doesn&#39;t allow you to update the name of a user&#39;s primary calendar. | [optional] 
**timezone** | **str** | (Google, Agent Accounts, and virtual calendars only) An [IANA timezone database](https://en.wikipedia.org/wiki/Tz_database) formatted string (for example, &#x60;America/New_York&#x60;). | [optional] 
**notetaker** | [**CalendarSync**](CalendarSync.md) |  | [optional] 

## Example

```python
from nylas_python_sdk.models.put_calendars_id_request import PutCalendarsIdRequest

# TODO update the JSON string below
json = "{}"
# create an instance of PutCalendarsIdRequest from a JSON string
put_calendars_id_request_instance = PutCalendarsIdRequest.from_json(json)
# print the JSON string representation of the object
print(PutCalendarsIdRequest.to_json())

# convert the object into a dict
put_calendars_id_request_dict = put_calendars_id_request_instance.to_dict()
# create an instance of PutCalendarsIdRequest from a dict
put_calendars_id_request_from_dict = PutCalendarsIdRequest.from_dict(put_calendars_id_request_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


