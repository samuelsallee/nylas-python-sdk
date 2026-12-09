# ConfigResolutionLayersInner


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**config_id** | **str** | The configuration ID. | [optional] 
**scope** | **str** | The scope of the configuration. | [optional] 
**notetaker_settings** | **str** | The settings that this configuration sets. | [optional] 

## Example

```python
from nylas_python_sdk.models.config_resolution_layers_inner import ConfigResolutionLayersInner

# TODO update the JSON string below
json = "{}"
# create an instance of ConfigResolutionLayersInner from a JSON string
config_resolution_layers_inner_instance = ConfigResolutionLayersInner.from_json(json)
# print the JSON string representation of the object
print(ConfigResolutionLayersInner.to_json())

# convert the object into a dict
config_resolution_layers_inner_dict = config_resolution_layers_inner_instance.to_dict()
# create an instance of ConfigResolutionLayersInner from a dict
config_resolution_layers_inner_from_dict = ConfigResolutionLayersInner.from_dict(config_resolution_layers_inner_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


