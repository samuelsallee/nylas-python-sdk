# InlineObject33


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**request_id** | **str** | The request ID. | [optional] 
**data** | [**List[InlineObject33DataInner]**](InlineObject33DataInner.md) |  | [optional] 

## Example

```python
from nylas_python_sdk.models.inline_object33 import InlineObject33

# TODO update the JSON string below
json = "{}"
# create an instance of InlineObject33 from a JSON string
inline_object33_instance = InlineObject33.from_json(json)
# print the JSON string representation of the object
print(InlineObject33.to_json())

# convert the object into a dict
inline_object33_dict = inline_object33_instance.to_dict()
# create an instance of InlineObject33 from a dict
inline_object33_from_dict = InlineObject33.from_dict(inline_object33_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


