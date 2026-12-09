# InlineObject79


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**request_id** | **str** | The ID of the request. | 
**error** | [**InlineObject79Error**](InlineObject79Error.md) |  | 

## Example

```python
from nylas_python_sdk.models.inline_object79 import InlineObject79

# TODO update the JSON string below
json = "{}"
# create an instance of InlineObject79 from a JSON string
inline_object79_instance = InlineObject79.from_json(json)
# print the JSON string representation of the object
print(InlineObject79.to_json())

# convert the object into a dict
inline_object79_dict = inline_object79_instance.to_dict()
# create an instance of InlineObject79 from a dict
inline_object79_from_dict = InlineObject79.from_dict(inline_object79_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


