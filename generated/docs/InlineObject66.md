# InlineObject66


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**request_id** | **str** | The request ID. | [optional] 
**data** | [**InlineObject66AllOfData**](InlineObject66AllOfData.md) |  | [optional] 

## Example

```python
from nylas_python_sdk.models.inline_object66 import InlineObject66

# TODO update the JSON string below
json = "{}"
# create an instance of InlineObject66 from a JSON string
inline_object66_instance = InlineObject66.from_json(json)
# print the JSON string representation of the object
print(InlineObject66.to_json())

# convert the object into a dict
inline_object66_dict = inline_object66_instance.to_dict()
# create an instance of InlineObject66 from a dict
inline_object66_from_dict = InlineObject66.from_dict(inline_object66_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


