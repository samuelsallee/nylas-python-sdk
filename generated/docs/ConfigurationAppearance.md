# ConfigurationAppearance

Appearance settings definitions for the Scheduling Page.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**your_key** | **str** | A key-value pair. For pre-defined keys for hosted Scheduling Pages, see [Styling options for hosted Scheduling Pages](/docs/v3/scheduler/customize-scheduler/#styling-options-for-hosted-scheduling-pages). | [optional] 

## Example

```python
from nylas_python_sdk.models.configuration_appearance import ConfigurationAppearance

# TODO update the JSON string below
json = "{}"
# create an instance of ConfigurationAppearance from a JSON string
configuration_appearance_instance = ConfigurationAppearance.from_json(json)
# print the JSON string representation of the object
print(ConfigurationAppearance.to_json())

# convert the object into a dict
configuration_appearance_dict = configuration_appearance_instance.to_dict()
# create an instance of ConfigurationAppearance from a dict
configuration_appearance_from_dict = ConfigurationAppearance.from_dict(configuration_appearance_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


