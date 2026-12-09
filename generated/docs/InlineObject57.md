# InlineObject57


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**request_id** | **str** | The request ID. | [optional] 
**data** | [**List[Resource]**](Resource.md) |  | [optional] 
**next_cursor** | **str** | A cursor pointing to the next page of results for the request. | [optional] 

## Example

```python
from nylas_python_sdk.models.inline_object57 import InlineObject57

# TODO update the JSON string below
json = "{}"
# create an instance of InlineObject57 from a JSON string
inline_object57_instance = InlineObject57.from_json(json)
# print the JSON string representation of the object
print(InlineObject57.to_json())

# convert the object into a dict
inline_object57_dict = inline_object57_instance.to_dict()
# create an instance of InlineObject57 from a dict
inline_object57_from_dict = InlineObject57.from_dict(inline_object57_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


