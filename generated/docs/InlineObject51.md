# InlineObject51


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**request_id** | **str** | The request ID. | [optional] 
**data** | [**InlineObject51AllOfData**](InlineObject51AllOfData.md) |  | [optional] 

## Example

```python
from nylas_python_sdk.models.inline_object51 import InlineObject51

# TODO update the JSON string below
json = "{}"
# create an instance of InlineObject51 from a JSON string
inline_object51_instance = InlineObject51.from_json(json)
# print the JSON string representation of the object
print(InlineObject51.to_json())

# convert the object into a dict
inline_object51_dict = inline_object51_instance.to_dict()
# create an instance of InlineObject51 from a dict
inline_object51_from_dict = InlineObject51.from_dict(inline_object51_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


