# InlineObject45


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**request_id** | **str** | The request ID. | [optional] 
**data** | [**Thread**](Thread.md) |  | [optional] 

## Example

```python
from nylas_python_sdk.models.inline_object45 import InlineObject45

# TODO update the JSON string below
json = "{}"
# create an instance of InlineObject45 from a JSON string
inline_object45_instance = InlineObject45.from_json(json)
# print the JSON string representation of the object
print(InlineObject45.to_json())

# convert the object into a dict
inline_object45_dict = inline_object45_instance.to_dict()
# create an instance of InlineObject45 from a dict
inline_object45_from_dict = InlineObject45.from_dict(inline_object45_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


