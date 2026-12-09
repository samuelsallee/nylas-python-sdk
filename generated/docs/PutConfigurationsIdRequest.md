# PutConfigurationsIdRequest


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**appearance** | [**ConfigurationAppearance**](ConfigurationAppearance.md) |  | [optional] 
**availability** | [**ConfigurationAvailability**](ConfigurationAvailability.md) |  | [optional] 
**event_booking** | [**ConfigurationEventBooking**](ConfigurationEventBooking.md) |  | [optional] 
**name** | **str** | The name of the Scheduling Page. | [optional] 
**participants** | [**List[ConfigurationParticipants]**](ConfigurationParticipants.md) | A list of participants to be included in the scheduled event.  Participants that provide availability (through an &#x60;availability&#x60; or &#x60;booking&#x60; block) must be associated with a valid Nylas grant, or the request fails. Participants supplied by email only don&#39;t require a grant. They&#39;re notification-only invitees who receive scheduling emails but don&#39;t affect availability calculation and can&#39;t be selected as a round-robin host.  This field isn&#39;t accepted for group or round-robin configurations, which are anchored to the organizer&#39;s own grant and calendar instead. | [optional] 
**requires_session_auth** | **bool** | When &#x60;true&#x60;, the [Availability](/docs/reference/api/availability/) and [Bookings](/docs/reference/api/bookings/) endpoints require a valid session ID to authenticate requests using the specified Configuration. This field may be &#x60;null&#x60; if not explicitly set on the configuration; treat &#x60;null&#x60; the same as &#x60;false&#x60; (the default behavior). | [optional] [default to False]
**scheduler** | [**ConfigurationScheduler**](ConfigurationScheduler.md) |  | [optional] 
**slug** | **str** | The slug for the Configuration object. This is an optional, unique identifier. You can use the slug instead of the &#x60;configuration_id&#x60; when making requests to the Nylas Scheduling endpoints. Slugs are unique to each Nylas application. This field may be &#x60;null&#x60; if no slug has been set. | [optional] 
**group_booking** | [**GroupBooking**](GroupBooking.md) |  | [optional] 
**type** | **str** | The type of event supported by the Configuration. When set to &#x60;group&#x60;, enables access to the [Group Events endpoints](/docs/reference/api/group-events/) and functionality. Defaults to empty (&#x60;\&quot;\&quot;&#x60;) for all existing Configurations. | [optional] 

## Example

```python
from nylas_python_sdk.models.put_configurations_id_request import PutConfigurationsIdRequest

# TODO update the JSON string below
json = "{}"
# create an instance of PutConfigurationsIdRequest from a JSON string
put_configurations_id_request_instance = PutConfigurationsIdRequest.from_json(json)
# print the JSON string representation of the object
print(PutConfigurationsIdRequest.to_json())

# convert the object into a dict
put_configurations_id_request_dict = put_configurations_id_request_instance.to_dict()
# create an instance of PutConfigurationsIdRequest from a dict
put_configurations_id_request_from_dict = PutConfigurationsIdRequest.from_dict(put_configurations_id_request_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


