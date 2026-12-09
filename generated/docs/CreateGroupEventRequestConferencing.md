# CreateGroupEventRequestConferencing

An object that lets you automatically create a conference, or enter conferencing details manually. You can't set both `conferencing` and `location` in the same request.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**provider** | **str** | The conferencing provider for the event. | 
**autocreate** | [**AutoConferencingAutocreate**](AutoConferencingAutocreate.md) |  | 
**details** | [**GoToMeetingDetails**](GoToMeetingDetails.md) |  | 

## Example

```python
from nylas_python_sdk.models.create_group_event_request_conferencing import CreateGroupEventRequestConferencing

# TODO update the JSON string below
json = "{}"
# create an instance of CreateGroupEventRequestConferencing from a JSON string
create_group_event_request_conferencing_instance = CreateGroupEventRequestConferencing.from_json(json)
# print the JSON string representation of the object
print(CreateGroupEventRequestConferencing.to_json())

# convert the object into a dict
create_group_event_request_conferencing_dict = create_group_event_request_conferencing_instance.to_dict()
# create an instance of CreateGroupEventRequestConferencing from a dict
create_group_event_request_conferencing_from_dict = CreateGroupEventRequestConferencing.from_dict(create_group_event_request_conferencing_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


