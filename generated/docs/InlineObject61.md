# InlineObject61


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**request_id** | **str** | The request ID. | [optional] 
**data** | [**List[ContactGroup]**](ContactGroup.md) |  | [optional] 
**next_cursor** | **str** | A cursor pointing to the next page of results for the request. | [optional] 

## Example

```python
from nylas_python_sdk.models.inline_object61 import InlineObject61

# TODO update the JSON string below
json = "{}"
# create an instance of InlineObject61 from a JSON string
inline_object61_instance = InlineObject61.from_json(json)
# print the JSON string representation of the object
print(InlineObject61.to_json())

# convert the object into a dict
inline_object61_dict = inline_object61_instance.to_dict()
# create an instance of InlineObject61 from a dict
inline_object61_from_dict = InlineObject61.from_dict(inline_object61_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


