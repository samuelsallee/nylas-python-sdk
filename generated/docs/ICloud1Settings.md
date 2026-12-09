# ICloud1Settings

A list of settings required by iCloud.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**username** | **str** | The user&#39;s iCloud email address. | [optional] 
**password** | **str** | The user&#39;s app password. | [optional] 

## Example

```python
from nylas_python_sdk.models.i_cloud1_settings import ICloud1Settings

# TODO update the JSON string below
json = "{}"
# create an instance of ICloud1Settings from a JSON string
i_cloud1_settings_instance = ICloud1Settings.from_json(json)
# print the JSON string representation of the object
print(ICloud1Settings.to_json())

# convert the object into a dict
i_cloud1_settings_dict = i_cloud1_settings_instance.to_dict()
# create an instance of ICloud1Settings from a dict
i_cloud1_settings_from_dict = ICloud1Settings.from_dict(i_cloud1_settings_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


