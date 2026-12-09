# Zoom

Zoom connector for managing meetings on behalf of users.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**provider** | **str** | The provider type. For Zoom providers, set to &#x60;zoom&#x60;. | 
**settings** | [**ZoomSettings**](ZoomSettings.md) |  | [optional] 

## Example

```python
from nylas_python_sdk.models.zoom import Zoom

# TODO update the JSON string below
json = "{}"
# create an instance of Zoom from a JSON string
zoom_instance = Zoom.from_json(json)
# print the JSON string representation of the object
print(Zoom.to_json())

# convert the object into a dict
zoom_dict = zoom_instance.to_dict()
# create an instance of Zoom from a dict
zoom_from_dict = Zoom.from_dict(zoom_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


