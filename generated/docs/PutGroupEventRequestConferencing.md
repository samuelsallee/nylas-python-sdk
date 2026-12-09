# PutGroupEventRequestConferencing

An object that lets you automatically create a conference, or enter conferencing details manually.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**provider** | **str** | The conferencing provider for the event. | 
**autocreate** | [**AutoConferencingAutocreate**](AutoConferencingAutocreate.md) |  | 
**details** | [**GoToMeetingDetails**](GoToMeetingDetails.md) |  | 

## Example

```python
from nylas_python_sdk.models.put_group_event_request_conferencing import PutGroupEventRequestConferencing

# TODO update the JSON string below
json = "{}"
# create an instance of PutGroupEventRequestConferencing from a JSON string
put_group_event_request_conferencing_instance = PutGroupEventRequestConferencing.from_json(json)
# print the JSON string representation of the object
print(PutGroupEventRequestConferencing.to_json())

# convert the object into a dict
put_group_event_request_conferencing_dict = put_group_event_request_conferencing_instance.to_dict()
# create an instance of PutGroupEventRequestConferencing from a dict
put_group_event_request_conferencing_from_dict = PutGroupEventRequestConferencing.from_dict(put_group_event_request_conferencing_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


