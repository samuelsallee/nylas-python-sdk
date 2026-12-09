# Appearance

An object that defines the appearance settings for the Scheduling Page. This field may be `null` if no appearance customization has been set.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**your_key** | **str** | A key-value pair. For pre-defined keys for hosted Scheduling Pages, see [Styling options for hosted Scheduling Pages](/docs/v3/scheduler/customize-scheduler/#styling-options-for-hosted-scheduling-pages). | [optional] 

## Example

```python
from nylas_python_sdk.models.appearance import Appearance

# TODO update the JSON string below
json = "{}"
# create an instance of Appearance from a JSON string
appearance_instance = Appearance.from_json(json)
# print the JSON string representation of the object
print(Appearance.to_json())

# convert the object into a dict
appearance_dict = appearance_instance.to_dict()
# create an instance of Appearance from a dict
appearance_from_dict = Appearance.from_dict(appearance_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


