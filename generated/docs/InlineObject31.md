# InlineObject31


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**request_id** | **str** | The request ID. | [optional] 
**data** | [**List[Message]**](Message.md) |  | [optional] 
**next_cursor** | **str** | A cursor pointing to the next page of results for the request. | [optional] 

## Example

```python
from nylas_python_sdk.models.inline_object31 import InlineObject31

# TODO update the JSON string below
json = "{}"
# create an instance of InlineObject31 from a JSON string
inline_object31_instance = InlineObject31.from_json(json)
# print the JSON string representation of the object
print(InlineObject31.to_json())

# convert the object into a dict
inline_object31_dict = inline_object31_instance.to_dict()
# create an instance of InlineObject31 from a dict
inline_object31_from_dict = InlineObject31.from_dict(inline_object31_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


