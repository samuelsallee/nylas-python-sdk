# AvailabilityResponse

The response to a successful request to get availability for a participant.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**order** | **List[str]** | (Round-robin events only) The order of participants in line to attend the proposed meeting. | [optional] 
**time_slots** | [**List[AvailabilityTimeSlot]**](AvailabilityTimeSlot.md) | An array of the available time slots when you can create a meeting using the requested settings. This field may be &#x60;null&#x60; if no time slots are available. Treat &#x60;null&#x60; the same as an empty array. | [optional] 

## Example

```python
from nylas_python_sdk.models.availability_response import AvailabilityResponse

# TODO update the JSON string below
json = "{}"
# create an instance of AvailabilityResponse from a JSON string
availability_response_instance = AvailabilityResponse.from_json(json)
# print the JSON string representation of the object
print(AvailabilityResponse.to_json())

# convert the object into a dict
availability_response_dict = availability_response_instance.to_dict()
# create an instance of AvailabilityResponse from a dict
availability_response_from_dict = AvailabilityResponse.from_dict(availability_response_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


