# CreateCalendarRequest


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**description** | **str** | (Not supported for iCloud or EWS) A brief description of the calendar. | [optional] 
**location** | **str** | (Not supported for iCloud or EWS) The geographic location of the calendar, as free-form text. | [optional] 
**metadata** | **Dict[str, str]** | The metadata associated with the object. For more information, see [Metadata](/docs/reference/api/#metadata). | [optional] 
**name** | **str** | The name of the calendar, up to 254 characters. For Agent Account calendars, the maximum is 100 characters. | 
**notetaker** | [**CalendarSync**](CalendarSync.md) |  | [optional] 
**timezone** | **str** | (Google, Agent Accounts, and virtual calendars only) An [IANA timezone database](https://en.wikipedia.org/wiki/Tz_database) formatted string (for example, &#x60;America/New_York&#x60;). | [optional] 

## Example

```python
from nylas_python_sdk.models.create_calendar_request import CreateCalendarRequest

# TODO update the JSON string below
json = "{}"
# create an instance of CreateCalendarRequest from a JSON string
create_calendar_request_instance = CreateCalendarRequest.from_json(json)
# print the JSON string representation of the object
print(CreateCalendarRequest.to_json())

# convert the object into a dict
create_calendar_request_dict = create_calendar_request_instance.to_dict()
# create an instance of CreateCalendarRequest from a dict
create_calendar_request_from_dict = CreateCalendarRequest.from_dict(create_calendar_request_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


