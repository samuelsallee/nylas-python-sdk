# Organizer

An object that contains information about an event's organizer.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**name** | **str** | The organizer&#39;s full name. | [optional] 
**email** | **str** | The organizer&#39;s email address.   For an event in a Google calendar, Nylas returns the &#x60;email&#x60; based on the calender type. - For a primary calendar, &#x60;email&#x60; is the same as the &#x60;calendar_id&#x60;. - For a non-primary calendar, &#x60;email&#x60; is set to the actual ID of the calendar. | [optional] 

## Example

```python
from nylas_python_sdk.models.organizer import Organizer

# TODO update the JSON string below
json = "{}"
# create an instance of Organizer from a JSON string
organizer_instance = Organizer.from_json(json)
# print the JSON string representation of the object
print(Organizer.to_json())

# convert the object into a dict
organizer_dict = organizer_instance.to_dict()
# create an instance of Organizer from a dict
organizer_from_dict = Organizer.from_dict(organizer_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


