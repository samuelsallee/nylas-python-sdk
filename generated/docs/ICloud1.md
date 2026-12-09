# ICloud1

Create an iCloud grant using an email address and app password.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**provider** | **str** | The user&#39;s provider. | 
**settings** | [**ICloud1Settings**](ICloud1Settings.md) |  | 

## Example

```python
from nylas_python_sdk.models.i_cloud1 import ICloud1

# TODO update the JSON string below
json = "{}"
# create an instance of ICloud1 from a JSON string
i_cloud1_instance = ICloud1.from_json(json)
# print the JSON string representation of the object
print(ICloud1.to_json())

# convert the object into a dict
i_cloud1_dict = i_cloud1_instance.to_dict()
# create an instance of ICloud1 from a dict
i_cloud1_from_dict = ICloud1.from_dict(i_cloud1_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


