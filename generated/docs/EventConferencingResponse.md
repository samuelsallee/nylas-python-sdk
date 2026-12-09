# EventConferencingResponse

An object that contains event conferencing details. Nylas appends the conference information to the Event `description`.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**provider** | **str** |  | [optional] 
**details** | [**EventConferencingResponseDetails**](EventConferencingResponseDetails.md) |  | [optional] 
**autocreate** | **str** | The autocreate settings Nylas used to generate the conference for the event.  After the conferencing provider creates the meeting, Nylas returns the concrete meeting information — such as the URL and meeting code — in the &#x60;details&#x60; object and appends it to the event &#x60;description&#x60;. For an autocreated conference, expect the response &#x60;conferencing&#x60; object to contain a &#x60;provider&#x60; and a &#x60;details&#x60; object once the meeting exists. | [optional] 

## Example

```python
from nylas_python_sdk.models.event_conferencing_response import EventConferencingResponse

# TODO update the JSON string below
json = "{}"
# create an instance of EventConferencingResponse from a JSON string
event_conferencing_response_instance = EventConferencingResponse.from_json(json)
# print the JSON string representation of the object
print(EventConferencingResponse.to_json())

# convert the object into a dict
event_conferencing_response_dict = event_conferencing_response_instance.to_dict()
# create an instance of EventConferencingResponse from a dict
event_conferencing_response_from_dict = EventConferencingResponse.from_dict(event_conferencing_response_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


