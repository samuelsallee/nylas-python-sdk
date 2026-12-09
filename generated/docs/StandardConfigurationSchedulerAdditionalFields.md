# StandardConfigurationSchedulerAdditionalFields

An object containing additional custom fields.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**example_field** | [**StandardConfigurationSchedulerAdditionalFieldsExampleField**](StandardConfigurationSchedulerAdditionalFieldsExampleField.md) |  | [optional] 

## Example

```python
from nylas_python_sdk.models.standard_configuration_scheduler_additional_fields import StandardConfigurationSchedulerAdditionalFields

# TODO update the JSON string below
json = "{}"
# create an instance of StandardConfigurationSchedulerAdditionalFields from a JSON string
standard_configuration_scheduler_additional_fields_instance = StandardConfigurationSchedulerAdditionalFields.from_json(json)
# print the JSON string representation of the object
print(StandardConfigurationSchedulerAdditionalFields.to_json())

# convert the object into a dict
standard_configuration_scheduler_additional_fields_dict = standard_configuration_scheduler_additional_fields_instance.to_dict()
# create an instance of StandardConfigurationSchedulerAdditionalFields from a dict
standard_configuration_scheduler_additional_fields_from_dict = StandardConfigurationSchedulerAdditionalFields.from_dict(standard_configuration_scheduler_additional_fields_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


