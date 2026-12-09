# InlineObject82


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**request_id** | **str** | The ID of the request. | 
**error** | [**InlineObject82Error**](InlineObject82Error.md) |  | 

## Example

```python
from nylas_python_sdk.models.inline_object82 import InlineObject82

# TODO update the JSON string below
json = "{}"
# create an instance of InlineObject82 from a JSON string
inline_object82_instance = InlineObject82.from_json(json)
# print the JSON string representation of the object
print(InlineObject82.to_json())

# convert the object into a dict
inline_object82_dict = inline_object82_instance.to_dict()
# create an instance of InlineObject82 from a dict
inline_object82_from_dict = InlineObject82.from_dict(inline_object82_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


