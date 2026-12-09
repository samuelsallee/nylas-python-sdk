# InlineObject62


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**request_id** | **str** | The request ID. | [optional] 
**data** | [**List[Notetaker]**](Notetaker.md) |  | [optional] 
**next_cursor** | **str** | A cursor pointing to the next page of results for the request. | [optional] 
**prev_cursor** | **str** | A cursor pointing to the previous page of results for the request. | [optional] 

## Example

```python
from nylas_python_sdk.models.inline_object62 import InlineObject62

# TODO update the JSON string below
json = "{}"
# create an instance of InlineObject62 from a JSON string
inline_object62_instance = InlineObject62.from_json(json)
# print the JSON string representation of the object
print(InlineObject62.to_json())

# convert the object into a dict
inline_object62_dict = inline_object62_instance.to_dict()
# create an instance of InlineObject62 from a dict
inline_object62_from_dict = InlineObject62.from_dict(inline_object62_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


