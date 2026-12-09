# InlineObject77


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**request_id** | **str** | The ID of the request. | 
**error** | [**InlineObject77Error**](InlineObject77Error.md) |  | 

## Example

```python
from nylas_python_sdk.models.inline_object77 import InlineObject77

# TODO update the JSON string below
json = "{}"
# create an instance of InlineObject77 from a JSON string
inline_object77_instance = InlineObject77.from_json(json)
# print the JSON string representation of the object
print(InlineObject77.to_json())

# convert the object into a dict
inline_object77_dict = inline_object77_instance.to_dict()
# create an instance of InlineObject77 from a dict
inline_object77_from_dict = InlineObject77.from_dict(inline_object77_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


