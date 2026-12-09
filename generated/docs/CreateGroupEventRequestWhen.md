# CreateGroupEventRequestWhen

An object representing the time and duration of the group event.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**start_time** | **int** | The event&#39;s start time, in seconds using the Unix timestamp format. | [optional] 
**end_time** | **int** | The event&#39;s end time, in seconds using the Unix timestamp format. | [optional] 
**start_timezone** | **str** | The timezone of the event&#39;s &#x60;start_time&#x60; as an [IANA-formatted](https://en.wikipedia.org/wiki/List_of_tz_database_time_zones) string.  If you define &#x60;start_timezone&#x60; in your request, you must also define &#x60;end_timezone&#x60;. | [optional] 
**end_timezone** | **str** | The timezone of the event&#39;s &#x60;end_time&#x60; as an [IANA-formatted](https://en.wikipedia.org/wiki/List_of_tz_database_time_zones) string.  If you define &#x60;end_timezone&#x60; in your request, you must also define &#x60;start_timezone&#x60;. | [optional] 

## Example

```python
from nylas_python_sdk.models.create_group_event_request_when import CreateGroupEventRequestWhen

# TODO update the JSON string below
json = "{}"
# create an instance of CreateGroupEventRequestWhen from a JSON string
create_group_event_request_when_instance = CreateGroupEventRequestWhen.from_json(json)
# print the JSON string representation of the object
print(CreateGroupEventRequestWhen.to_json())

# convert the object into a dict
create_group_event_request_when_dict = create_group_event_request_when_instance.to_dict()
# create an instance of CreateGroupEventRequestWhen from a dict
create_group_event_request_when_from_dict = CreateGroupEventRequestWhen.from_dict(create_group_event_request_when_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


