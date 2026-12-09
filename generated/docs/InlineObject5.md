# InlineObject5


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**request_id** | **str** | The request ID. | [optional] 
**data** | [**List[InlineObject5DataInner]**](InlineObject5DataInner.md) |  | [optional] 

## Example

```python
from nylas_python_sdk.models.inline_object5 import InlineObject5

# TODO update the JSON string below
json = "{}"
# create an instance of InlineObject5 from a JSON string
inline_object5_instance = InlineObject5.from_json(json)
# print the JSON string representation of the object
print(InlineObject5.to_json())

# convert the object into a dict
inline_object5_dict = inline_object5_instance.to_dict()
# create an instance of InlineObject5 from a dict
inline_object5_from_dict = InlineObject5.from_dict(inline_object5_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


