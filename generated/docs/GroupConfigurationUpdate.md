# GroupConfigurationUpdate

All fields are optional. Nylas merges the fields you include into the existing Configuration and keeps the current value of every field you leave out.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**appearance** | [**ConfigurationAppearance**](ConfigurationAppearance.md) |  | [optional] 
**group_booking** | [**GroupBooking**](GroupBooking.md) |  | [optional] 
**name** | **str** | The name of the Scheduling Page. | [optional] 
**requires_session_auth** | **bool** | When &#x60;true&#x60;, the [Availability](/docs/reference/api/availability/) and [Bookings](/docs/reference/api/bookings/) endpoints require a valid session ID to authenticate requests using the specified Configuration. This field may be &#x60;null&#x60; if not explicitly set on the configuration; treat &#x60;null&#x60; the same as &#x60;false&#x60; (the default behavior). | [optional] [default to False]
**scheduler** | [**ConfigurationScheduler**](ConfigurationScheduler.md) |  | [optional] 
**slug** | **str** | The slug for the Configuration object. This is an optional, unique identifier. You can use the slug instead of the &#x60;configuration_id&#x60; when making requests to the Nylas Scheduling endpoints. Slugs are unique to each Nylas application. This field may be &#x60;null&#x60; if no slug has been set. | [optional] 
**type** | **str** | The type of event supported by the Configuration. When set to &#x60;group&#x60;, enables access to the [Group Events endpoints](/docs/reference/api/group-events/) and functionality. Defaults to empty (&#x60;\&quot;\&quot;&#x60;) for all existing Configurations. | [optional] 

## Example

```python
from nylas_python_sdk.models.group_configuration_update import GroupConfigurationUpdate

# TODO update the JSON string below
json = "{}"
# create an instance of GroupConfigurationUpdate from a JSON string
group_configuration_update_instance = GroupConfigurationUpdate.from_json(json)
# print the JSON string representation of the object
print(GroupConfigurationUpdate.to_json())

# convert the object into a dict
group_configuration_update_dict = group_configuration_update_instance.to_dict()
# create an instance of GroupConfigurationUpdate from a dict
group_configuration_update_from_dict = GroupConfigurationUpdate.from_dict(group_configuration_update_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


