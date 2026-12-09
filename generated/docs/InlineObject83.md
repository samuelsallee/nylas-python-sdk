# InlineObject83


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**request_id** | **str** | The ID of the request. | 
**data** | [**List[Workflow]**](Workflow.md) |  | 
**next_cursor** | **str** | A cursor pointing to the next page of results for the request. | 

## Example

```python
from nylas_python_sdk.models.inline_object83 import InlineObject83

# TODO update the JSON string below
json = "{}"
# create an instance of InlineObject83 from a JSON string
inline_object83_instance = InlineObject83.from_json(json)
# print the JSON string representation of the object
print(InlineObject83.to_json())

# convert the object into a dict
inline_object83_dict = inline_object83_instance.to_dict()
# create an instance of InlineObject83 from a dict
inline_object83_from_dict = InlineObject83.from_dict(inline_object83_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


