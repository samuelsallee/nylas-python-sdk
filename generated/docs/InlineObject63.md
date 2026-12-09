# InlineObject63


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**request_id** | **str** | The request ID. | [optional] 
**data** | [**Notetaker**](Notetaker.md) |  | [optional] 

## Example

```python
from nylas_python_sdk.models.inline_object63 import InlineObject63

# TODO update the JSON string below
json = "{}"
# create an instance of InlineObject63 from a JSON string
inline_object63_instance = InlineObject63.from_json(json)
# print the JSON string representation of the object
print(InlineObject63.to_json())

# convert the object into a dict
inline_object63_dict = inline_object63_instance.to_dict()
# create an instance of InlineObject63 from a dict
inline_object63_from_dict = InlineObject63.from_dict(inline_object63_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


