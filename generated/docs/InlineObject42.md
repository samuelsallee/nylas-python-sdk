# InlineObject42


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**request_id** | **str** | The request ID. | [optional] 
**data** | [**List[Draft]**](Draft.md) |  | [optional] 
**next_cursor** | **str** | A cursor pointing to the next page of results for the request. | [optional] 

## Example

```python
from nylas_python_sdk.models.inline_object42 import InlineObject42

# TODO update the JSON string below
json = "{}"
# create an instance of InlineObject42 from a JSON string
inline_object42_instance = InlineObject42.from_json(json)
# print the JSON string representation of the object
print(InlineObject42.to_json())

# convert the object into a dict
inline_object42_dict = inline_object42_instance.to_dict()
# create an instance of InlineObject42 from a dict
inline_object42_from_dict = InlineObject42.from_dict(inline_object42_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


