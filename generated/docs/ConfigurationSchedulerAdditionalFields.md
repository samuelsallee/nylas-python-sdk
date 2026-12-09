# ConfigurationSchedulerAdditionalFields

The definitions for additional fields in the Scheduler UI. Guests see every field on the scheduling page when they book an event, except fields with `type: metadata`.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**label** | **str** | The text label to be displayed in the Scheduler UI. | 
**type** | **str** | The field type. A &#x60;metadata&#x60; field is hidden from the guest: it doesn&#39;t appear on the booking form or in Scheduler&#39;s email notifications. When a guest submits the booking form, the Scheduler UI sends the field&#39;s &#x60;default&#x60; value with the booking, and booking webhooks include it in &#x60;booking_info.additional_fields&#x60;. | 
**required** | **bool** | Whether the guest must fill in the field when booking an event. &#x60;POST /v3/scheduling/bookings&#x60; doesn&#39;t check it. | 
**default** | **str** | The default value for the field.   - For the &#x60;metadata&#x60; type, this field stores the value. The Scheduler UI sends it with each booking. &#x60;POST /v3/scheduling/bookings&#x60; doesn&#39;t, so pass the value in the request&#39;s &#x60;additional_fields&#x60;. - For other types, this field sets the default value in the form, which is pre-filled when a guest books an event. | [optional] 
**pattern** | **str** | A regular expression pattern that the value of the field must match. &#x60;POST /v3/scheduling/bookings&#x60; doesn&#39;t check it. | [optional] 
**order** | **int** | The order in which the field will be displayed in the Scheduler UI. Fields with lower order values will be displayed first. | [optional] 
**options** | **List[str]** | A list of options for the &#x60;dropdown&#x60; or &#x60;radio_button&#x60; types. This field is required for the &#x60;dropdown&#x60; and &#x60;radio_button&#x60; types. | [optional] 

## Example

```python
from nylas_python_sdk.models.configuration_scheduler_additional_fields import ConfigurationSchedulerAdditionalFields

# TODO update the JSON string below
json = "{}"
# create an instance of ConfigurationSchedulerAdditionalFields from a JSON string
configuration_scheduler_additional_fields_instance = ConfigurationSchedulerAdditionalFields.from_json(json)
# print the JSON string representation of the object
print(ConfigurationSchedulerAdditionalFields.to_json())

# convert the object into a dict
configuration_scheduler_additional_fields_dict = configuration_scheduler_additional_fields_instance.to_dict()
# create an instance of ConfigurationSchedulerAdditionalFields from a dict
configuration_scheduler_additional_fields_from_dict = ConfigurationSchedulerAdditionalFields.from_dict(configuration_scheduler_additional_fields_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


