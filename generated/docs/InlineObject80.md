# InlineObject80


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**request_id** | **str** | The ID of the request. | 
**data** | [**InlineObject80Data**](InlineObject80Data.md) |  | 

## Example

```python
from nylas_python_sdk.models.inline_object80 import InlineObject80

# TODO update the JSON string below
json = "{}"
# create an instance of InlineObject80 from a JSON string
inline_object80_instance = InlineObject80.from_json(json)
# print the JSON string representation of the object
print(InlineObject80.to_json())

# convert the object into a dict
inline_object80_dict = inline_object80_instance.to_dict()
# create an instance of InlineObject80 from a dict
inline_object80_from_dict = InlineObject80.from_dict(inline_object80_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


