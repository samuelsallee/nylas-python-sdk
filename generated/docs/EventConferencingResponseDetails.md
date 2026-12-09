# EventConferencingResponseDetails

An object that contains the conferencing details. Nylas returns the same set of fields for every `provider`, and populates only the fields that the provider supplies:  - Google Meet: `url`, `meeting_code`, `phone`, `pin`. - Zoom Meeting: `url`, `meeting_code`, `password`, `phone`. - Microsoft Teams: `url`. - WebEx: `url`, `password`, `pin`, `phone`. - GoToMeeting: `url`, `meeting_code`, `password`, `phone`.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**url** | **str** | The URL for the conference. | [optional] 
**meeting_code** | **str** | A unique ID associated with the conference (Google Meet, Zoom Meeting, GoToMeeting). | [optional] 
**password** | **str** | The password for the conference, if applicable (Zoom Meeting, WebEx, GoToMeeting). | [optional] 
**pin** | **str** | The PIN for the conference, if applicable (Google Meet, WebEx). | [optional] 
**phone** | **List[str]** | The phone numbers associated with the conference (Google Meet, Zoom Meeting, WebEx, GoToMeeting). | [optional] 

## Example

```python
from nylas_python_sdk.models.event_conferencing_response_details import EventConferencingResponseDetails

# TODO update the JSON string below
json = "{}"
# create an instance of EventConferencingResponseDetails from a JSON string
event_conferencing_response_details_instance = EventConferencingResponseDetails.from_json(json)
# print the JSON string representation of the object
print(EventConferencingResponseDetails.to_json())

# convert the object into a dict
event_conferencing_response_details_dict = event_conferencing_response_details_instance.to_dict()
# create an instance of EventConferencingResponseDetails from a dict
event_conferencing_response_details_from_dict = EventConferencingResponseDetails.from_dict(event_conferencing_response_details_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


