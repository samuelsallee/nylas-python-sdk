# InlineObject87


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**request_id** | **str** | The request ID. | [optional] 
**data** | [**List[InlineObject87AllOfDataInner]**](InlineObject87AllOfDataInner.md) |  | [optional] 
**next_cursor** | **str** | A cursor pointing to the next page of results for the request. | [optional] 

## Example

```python
from nylas_python_sdk.models.inline_object87 import InlineObject87

# TODO update the JSON string below
json = "{}"
# create an instance of InlineObject87 from a JSON string
inline_object87_instance = InlineObject87.from_json(json)
# print the JSON string representation of the object
print(InlineObject87.to_json())

# convert the object into a dict
inline_object87_dict = inline_object87_instance.to_dict()
# create an instance of InlineObject87 from a dict
inline_object87_from_dict = InlineObject87.from_dict(inline_object87_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


