# InlineObject56


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**request_id** | **str** | The request ID. | [optional] 
**data** | [**InlineObject56AllOfData**](InlineObject56AllOfData.md) |  | [optional] 

## Example

```python
from nylas_python_sdk.models.inline_object56 import InlineObject56

# TODO update the JSON string below
json = "{}"
# create an instance of InlineObject56 from a JSON string
inline_object56_instance = InlineObject56.from_json(json)
# print the JSON string representation of the object
print(InlineObject56.to_json())

# convert the object into a dict
inline_object56_dict = inline_object56_instance.to_dict()
# create an instance of InlineObject56 from a dict
inline_object56_from_dict = InlineObject56.from_dict(inline_object56_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


