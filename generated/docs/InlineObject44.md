# InlineObject44


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**request_id** | **str** | The request ID. | [optional] 
**data** | [**List[Thread]**](Thread.md) |  | [optional] 
**next_cursor** | **str** | A cursor pointing to the next page of results for the request. | [optional] 

## Example

```python
from nylas_python_sdk.models.inline_object44 import InlineObject44

# TODO update the JSON string below
json = "{}"
# create an instance of InlineObject44 from a JSON string
inline_object44_instance = InlineObject44.from_json(json)
# print the JSON string representation of the object
print(InlineObject44.to_json())

# convert the object into a dict
inline_object44_dict = inline_object44_instance.to_dict()
# create an instance of InlineObject44 from a dict
inline_object44_from_dict = InlineObject44.from_dict(inline_object44_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


