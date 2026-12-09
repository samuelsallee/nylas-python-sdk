# InlineObject41


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**request_id** | **str** | The request ID. | [optional] 
**data** | [**Signature**](Signature.md) |  | [optional] 

## Example

```python
from nylas_python_sdk.models.inline_object41 import InlineObject41

# TODO update the JSON string below
json = "{}"
# create an instance of InlineObject41 from a JSON string
inline_object41_instance = InlineObject41.from_json(json)
# print the JSON string representation of the object
print(InlineObject41.to_json())

# convert the object into a dict
inline_object41_dict = inline_object41_instance.to_dict()
# create an instance of InlineObject41 from a dict
inline_object41_from_dict = InlineObject41.from_dict(inline_object41_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


