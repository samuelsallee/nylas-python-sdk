# InlineObject58


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**request_id** | **str** | The request ID. | [optional] 
**data** | [**List[Contact]**](Contact.md) |  | [optional] 
**next_cursor** | **str** | A cursor pointing to the next page of results for the request. | [optional] 

## Example

```python
from nylas_python_sdk.models.inline_object58 import InlineObject58

# TODO update the JSON string below
json = "{}"
# create an instance of InlineObject58 from a JSON string
inline_object58_instance = InlineObject58.from_json(json)
# print the JSON string representation of the object
print(InlineObject58.to_json())

# convert the object into a dict
inline_object58_dict = inline_object58_instance.to_dict()
# create an instance of InlineObject58 from a dict
inline_object58_from_dict = InlineObject58.from_dict(inline_object58_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


