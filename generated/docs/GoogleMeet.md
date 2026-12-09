# GoogleMeet

Manually attach Google Meet details to the event.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**provider** | **str** | The conferencing provider for the event. | [optional] 
**details** | [**GoogleMeetDetails**](GoogleMeetDetails.md) |  | 

## Example

```python
from nylas_python_sdk.models.google_meet import GoogleMeet

# TODO update the JSON string below
json = "{}"
# create an instance of GoogleMeet from a JSON string
google_meet_instance = GoogleMeet.from_json(json)
# print the JSON string representation of the object
print(GoogleMeet.to_json())

# convert the object into a dict
google_meet_dict = google_meet_instance.to_dict()
# create an instance of GoogleMeet from a dict
google_meet_from_dict = GoogleMeet.from_dict(google_meet_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


