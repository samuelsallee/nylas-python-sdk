# ConfigResolutionFieldsValueNormalizationDependency

The setting that caused the change.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**var_field** | **str** | The name of the setting. | [optional] 
**source** | **str** | The ID of the configuration that supplied that setting&#39;s value. | [optional] 

## Example

```python
from nylas_python_sdk.models.config_resolution_fields_value_normalization_dependency import ConfigResolutionFieldsValueNormalizationDependency

# TODO update the JSON string below
json = "{}"
# create an instance of ConfigResolutionFieldsValueNormalizationDependency from a JSON string
config_resolution_fields_value_normalization_dependency_instance = ConfigResolutionFieldsValueNormalizationDependency.from_json(json)
# print the JSON string representation of the object
print(ConfigResolutionFieldsValueNormalizationDependency.to_json())

# convert the object into a dict
config_resolution_fields_value_normalization_dependency_dict = config_resolution_fields_value_normalization_dependency_instance.to_dict()
# create an instance of ConfigResolutionFieldsValueNormalizationDependency from a dict
config_resolution_fields_value_normalization_dependency_from_dict = ConfigResolutionFieldsValueNormalizationDependency.from_dict(config_resolution_fields_value_normalization_dependency_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


