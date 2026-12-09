# StandardConfigurationSchedulerAdditionalFieldsExampleField


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**label** | **str** | The text label to be displayed in the Scheduler UI. | [optional] 
**order** | **int** | The order in which the field is displayed in the Scheduler UI. Fields with lower order values are displayed first. | [optional] 
**required** | **bool** | When &#x60;true&#x60;, marks the field as required. | [optional] 
**type** | **str** | The field type. | [optional] 

## Example

```python
from nylas_python_sdk.models.standard_configuration_scheduler_additional_fields_example_field import StandardConfigurationSchedulerAdditionalFieldsExampleField

# TODO update the JSON string below
json = "{}"
# create an instance of StandardConfigurationSchedulerAdditionalFieldsExampleField from a JSON string
standard_configuration_scheduler_additional_fields_example_field_instance = StandardConfigurationSchedulerAdditionalFieldsExampleField.from_json(json)
# print the JSON string representation of the object
print(StandardConfigurationSchedulerAdditionalFieldsExampleField.to_json())

# convert the object into a dict
standard_configuration_scheduler_additional_fields_example_field_dict = standard_configuration_scheduler_additional_fields_example_field_instance.to_dict()
# create an instance of StandardConfigurationSchedulerAdditionalFieldsExampleField from a dict
standard_configuration_scheduler_additional_fields_example_field_from_dict = StandardConfigurationSchedulerAdditionalFieldsExampleField.from_dict(standard_configuration_scheduler_additional_fields_example_field_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


