# InlineObject40


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**request_id** | **str** | The request ID. | [optional] 
**data** | [**List[Signature]**](Signature.md) |  | [optional] 
**next_cursor** | **str** | A cursor pointing to the next page of results for the request. | [optional] 

## Example

```python
from nylas_python_sdk.models.inline_object40 import InlineObject40

# TODO update the JSON string below
json = "{}"
# create an instance of InlineObject40 from a JSON string
inline_object40_instance = InlineObject40.from_json(json)
# print the JSON string representation of the object
print(InlineObject40.to_json())

# convert the object into a dict
inline_object40_dict = inline_object40_instance.to_dict()
# create an instance of InlineObject40 from a dict
inline_object40_from_dict = InlineObject40.from_dict(inline_object40_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


