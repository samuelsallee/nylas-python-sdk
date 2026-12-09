# ConfigResolution

Details about how Nylas resolved this Notetaker's settings from the configuration hierarchy. Returned only when the request includes `config_details=true`.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**fields** | [**Dict[str, ConfigResolutionFieldsValue]**](ConfigResolutionFieldsValue.md) | The source of each resolved setting, keyed by setting name. | [optional] 
**layers** | [**List[ConfigResolutionLayersInner]**](ConfigResolutionLayersInner.md) | The configurations in the hierarchy. Each one shows its own settings, before inheritance. | [optional] 

## Example

```python
from nylas_python_sdk.models.config_resolution import ConfigResolution

# TODO update the JSON string below
json = "{}"
# create an instance of ConfigResolution from a JSON string
config_resolution_instance = ConfigResolution.from_json(json)
# print the JSON string representation of the object
print(ConfigResolution.to_json())

# convert the object into a dict
config_resolution_dict = config_resolution_instance.to_dict()
# create an instance of ConfigResolution from a dict
config_resolution_from_dict = ConfigResolution.from_dict(config_resolution_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


