# ConfigResolutionFieldsValueNormalization

Included when Nylas changed the configured value because a setting that it depends on is turned off.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**configured_value** | **object** | The value set in the configuration. | [optional] 
**normalized_value** | **object** | The value in effect. | [optional] 
**dependency** | [**ConfigResolutionFieldsValueNormalizationDependency**](ConfigResolutionFieldsValueNormalizationDependency.md) |  | [optional] 

## Example

```python
from nylas_python_sdk.models.config_resolution_fields_value_normalization import ConfigResolutionFieldsValueNormalization

# TODO update the JSON string below
json = "{}"
# create an instance of ConfigResolutionFieldsValueNormalization from a JSON string
config_resolution_fields_value_normalization_instance = ConfigResolutionFieldsValueNormalization.from_json(json)
# print the JSON string representation of the object
print(ConfigResolutionFieldsValueNormalization.to_json())

# convert the object into a dict
config_resolution_fields_value_normalization_dict = config_resolution_fields_value_normalization_instance.to_dict()
# create an instance of ConfigResolutionFieldsValueNormalization from a dict
config_resolution_fields_value_normalization_from_dict = ConfigResolutionFieldsValueNormalization.from_dict(config_resolution_fields_value_normalization_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


