# ICloud

iCloud connector. No app credentials required.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**provider** | **str** | The provider type, in this case &#x60;icloud&#x60;. See [Authenticating iCloud accounts](/docs/provider-guides/icloud/) for more information. | 

## Example

```python
from nylas_python_sdk.models.i_cloud import ICloud

# TODO update the JSON string below
json = "{}"
# create an instance of ICloud from a JSON string
i_cloud_instance = ICloud.from_json(json)
# print the JSON string representation of the object
print(ICloud.to_json())

# convert the object into a dict
i_cloud_dict = i_cloud_instance.to_dict()
# create an instance of ICloud from a dict
i_cloud_from_dict = ICloud.from_dict(i_cloud_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


