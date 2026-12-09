# InlineObject76


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**request_id** | **str** | The ID of the request. | 
**data** | [**List[Template]**](Template.md) |  | 
**next_cursor** | **str** | A cursor pointing to the next page of results for the request. | 

## Example

```python
from nylas_python_sdk.models.inline_object76 import InlineObject76

# TODO update the JSON string below
json = "{}"
# create an instance of InlineObject76 from a JSON string
inline_object76_instance = InlineObject76.from_json(json)
# print the JSON string representation of the object
print(InlineObject76.to_json())

# convert the object into a dict
inline_object76_dict = inline_object76_instance.to_dict()
# create an instance of InlineObject76 from a dict
inline_object76_from_dict = InlineObject76.from_dict(inline_object76_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


