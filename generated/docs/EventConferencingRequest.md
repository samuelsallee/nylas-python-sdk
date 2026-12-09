# EventConferencingRequest

An object that lets you automatically create a conference, or enter conferencing details manually.  You can't use `autocreate` and `details` in the same request. If you do, Nylas returns an error.  Nylas stores conference information in the event description. To remove conference details, set `conferencing` to `{}` and remove the corresponding conference information from the description in the same request.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**provider** | **str** | The conferencing provider for the event. | 
**autocreate** | [**AutoConferencingAutocreate**](AutoConferencingAutocreate.md) |  | 
**details** | [**GoToMeetingDetails**](GoToMeetingDetails.md) |  | 

## Example

```python
from nylas_python_sdk.models.event_conferencing_request import EventConferencingRequest

# TODO update the JSON string below
json = "{}"
# create an instance of EventConferencingRequest from a JSON string
event_conferencing_request_instance = EventConferencingRequest.from_json(json)
# print the JSON string representation of the object
print(EventConferencingRequest.to_json())

# convert the object into a dict
event_conferencing_request_dict = event_conferencing_request_instance.to_dict()
# create an instance of EventConferencingRequest from a dict
event_conferencing_request_from_dict = EventConferencingRequest.from_dict(event_conferencing_request_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


