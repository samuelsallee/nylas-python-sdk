# InlineObject55


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**request_id** | **str** | The request ID. | [optional] 
**data** | [**List[EventBatchResult]**](EventBatchResult.md) | One result for each operation, in the same order as &#x60;operations&#x60; in the request. | [optional] 

## Example

```python
from nylas_python_sdk.models.inline_object55 import InlineObject55

# TODO update the JSON string below
json = "{}"
# create an instance of InlineObject55 from a JSON string
inline_object55_instance = InlineObject55.from_json(json)
# print the JSON string representation of the object
print(InlineObject55.to_json())

# convert the object into a dict
inline_object55_dict = inline_object55_instance.to_dict()
# create an instance of InlineObject55 from a dict
inline_object55_from_dict = InlineObject55.from_dict(inline_object55_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


