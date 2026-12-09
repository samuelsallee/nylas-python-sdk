# ConfigResolutionFieldsValue


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**source** | **str** | The ID of the configuration that supplied the setting&#39;s value. | [optional] 
**normalization** | [**ConfigResolutionFieldsValueNormalization**](ConfigResolutionFieldsValueNormalization.md) |  | [optional] 

## Example

```python
from nylas_python_sdk.models.config_resolution_fields_value import ConfigResolutionFieldsValue

# TODO update the JSON string below
json = "{}"
# create an instance of ConfigResolutionFieldsValue from a JSON string
config_resolution_fields_value_instance = ConfigResolutionFieldsValue.from_json(json)
# print the JSON string representation of the object
print(ConfigResolutionFieldsValue.to_json())

# convert the object into a dict
config_resolution_fields_value_dict = config_resolution_fields_value_instance.to_dict()
# create an instance of ConfigResolutionFieldsValue from a dict
config_resolution_fields_value_from_dict = ConfigResolutionFieldsValue.from_dict(config_resolution_fields_value_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


