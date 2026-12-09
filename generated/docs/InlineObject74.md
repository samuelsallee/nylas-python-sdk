# InlineObject74


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**request_id** | **str** | The request ID. | [optional] 
**data** | [**InlineObject74AllOfData**](InlineObject74AllOfData.md) |  | [optional] 

## Example

```python
from nylas_python_sdk.models.inline_object74 import InlineObject74

# TODO update the JSON string below
json = "{}"
# create an instance of InlineObject74 from a JSON string
inline_object74_instance = InlineObject74.from_json(json)
# print the JSON string representation of the object
print(InlineObject74.to_json())

# convert the object into a dict
inline_object74_dict = inline_object74_instance.to_dict()
# create an instance of InlineObject74 from a dict
inline_object74_from_dict = InlineObject74.from_dict(inline_object74_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


