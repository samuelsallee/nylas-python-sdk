# GoogleMeetDetails

An object that contains Google Meet conferencing details.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**url** | **str** | The URL for the Google Meet conference. | 
**phone** | **List[str]** | The phone number associated with the Google Meet conference. This array accepts only one phone number. | [optional] 
**pin** | **str** | The PIN associated with the Google Meet conference, if applicable. | [optional] 

## Example

```python
from nylas_python_sdk.models.google_meet_details import GoogleMeetDetails

# TODO update the JSON string below
json = "{}"
# create an instance of GoogleMeetDetails from a JSON string
google_meet_details_instance = GoogleMeetDetails.from_json(json)
# print the JSON string representation of the object
print(GoogleMeetDetails.to_json())

# convert the object into a dict
google_meet_details_dict = google_meet_details_instance.to_dict()
# create an instance of GoogleMeetDetails from a dict
google_meet_details_from_dict = GoogleMeetDetails.from_dict(google_meet_details_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


