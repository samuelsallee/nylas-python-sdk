# AvailabilitySpecificTimeAvailability

A specific date and time range when the participant is available.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**var_date** | **str** | The date in &#x60;YYYY-MM-DD&#x60; format. | 
**end** | **str** | The end time in &#x60;HH:MM&#x60; format (24-hour). | 
**start** | **str** | The start time in &#x60;HH:MM&#x60; format (24-hour). | 
**timezone** | **str** | The participant&#39;s IANA timezone for this availability window. | 

## Example

```python
from nylas_python_sdk.models.availability_specific_time_availability import AvailabilitySpecificTimeAvailability

# TODO update the JSON string below
json = "{}"
# create an instance of AvailabilitySpecificTimeAvailability from a JSON string
availability_specific_time_availability_instance = AvailabilitySpecificTimeAvailability.from_json(json)
# print the JSON string representation of the object
print(AvailabilitySpecificTimeAvailability.to_json())

# convert the object into a dict
availability_specific_time_availability_dict = availability_specific_time_availability_instance.to_dict()
# create an instance of AvailabilitySpecificTimeAvailability from a dict
availability_specific_time_availability_from_dict = AvailabilitySpecificTimeAvailability.from_dict(availability_specific_time_availability_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


