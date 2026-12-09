# InlineObject30


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**error** | [**InlineObject30Error**](InlineObject30Error.md) |  | [optional] 
**request_id** | **str** | The unique ID of the request that generated this response. | [optional] 

## Example

```python
from nylas_python_sdk.models.inline_object30 import InlineObject30

# TODO update the JSON string below
json = "{}"
# create an instance of InlineObject30 from a JSON string
inline_object30_instance = InlineObject30.from_json(json)
# print the JSON string representation of the object
print(InlineObject30.to_json())

# convert the object into a dict
inline_object30_dict = inline_object30_instance.to_dict()
# create an instance of InlineObject30 from a dict
inline_object30_from_dict = InlineObject30.from_dict(inline_object30_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


