# InlineObject53


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**request_id** | **str** | The request ID. | [optional] 
**data** | [**List[EventCommon]**](EventCommon.md) |  | [optional] 
**next_cursor** | **str** | A cursor pointing to the next page of results for the request. | [optional] 

## Example

```python
from nylas_python_sdk.models.inline_object53 import InlineObject53

# TODO update the JSON string below
json = "{}"
# create an instance of InlineObject53 from a JSON string
inline_object53_instance = InlineObject53.from_json(json)
# print the JSON string representation of the object
print(InlineObject53.to_json())

# convert the object into a dict
inline_object53_dict = inline_object53_instance.to_dict()
# create an instance of InlineObject53 from a dict
inline_object53_from_dict = InlineObject53.from_dict(inline_object53_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


