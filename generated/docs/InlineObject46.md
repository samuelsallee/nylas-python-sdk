# InlineObject46


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**request_id** | **str** | The request ID. | [optional] 
**data** | [**List[Folder]**](Folder.md) |  | [optional] 
**next_cursor** | **str** | A cursor pointing to the next page of results for the request. | [optional] 

## Example

```python
from nylas_python_sdk.models.inline_object46 import InlineObject46

# TODO update the JSON string below
json = "{}"
# create an instance of InlineObject46 from a JSON string
inline_object46_instance = InlineObject46.from_json(json)
# print the JSON string representation of the object
print(InlineObject46.to_json())

# convert the object into a dict
inline_object46_dict = inline_object46_instance.to_dict()
# create an instance of InlineObject46 from a dict
inline_object46_from_dict = InlineObject46.from_dict(inline_object46_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


