# StandardConfiguration1AllOfData


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**appearance** | **str** |  | [optional] 
**availability** | [**StandardConfigurationAvailability**](StandardConfigurationAvailability.md) |  | [optional] 
**event_booking** | [**StandardConfigurationEventBooking**](StandardConfigurationEventBooking.md) |  | [optional] 
**booking_url** | **str** | The URL of the hosted Scheduling Page for the Configuration. Nylas omits this field when the Configuration has no &#x60;slug&#x60; or when &#x60;requires_session_auth&#x60; is &#x60;true&#x60;. | [optional] 
**id** | **str** | The Configuration ID. | [optional] 
**name** | **str** | The name of the Scheduling Page. | [optional] 
**participants** | [**List[StandardConfigurationParticipantsInner]**](StandardConfigurationParticipantsInner.md) | A list of participants included in the scheduled event. | [optional] 
**requires_session_auth** | **bool** | When &#x60;true&#x60;, the scheduling Availability and Bookings endpoints require a valid session ID to authenticate requests using the Configuration. This field may be &#x60;null&#x60; if not explicitly set; treat &#x60;null&#x60; the same as &#x60;false&#x60;. | [optional] 
**scheduler** | [**StandardConfigurationScheduler**](StandardConfigurationScheduler.md) |  | [optional] 
**slug** | **str** | The Configuration slug. You can use this instead of the &#x60;configuration_id&#x60; when making requests to other Scheduling endpoints. This field may be &#x60;null&#x60; if no slug has been set. | [optional] 

## Example

```python
from nylas_python_sdk.models.standard_configuration1_all_of_data import StandardConfiguration1AllOfData

# TODO update the JSON string below
json = "{}"
# create an instance of StandardConfiguration1AllOfData from a JSON string
standard_configuration1_all_of_data_instance = StandardConfiguration1AllOfData.from_json(json)
# print the JSON string representation of the object
print(StandardConfiguration1AllOfData.to_json())

# convert the object into a dict
standard_configuration1_all_of_data_dict = standard_configuration1_all_of_data_instance.to_dict()
# create an instance of StandardConfiguration1AllOfData from a dict
standard_configuration1_all_of_data_from_dict = StandardConfiguration1AllOfData.from_dict(standard_configuration1_all_of_data_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


