# InlineObject59


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**request_id** | **str** | The request ID. | [optional] 
**data** | [**Contact**](Contact.md) |  | [optional] 

## Example

```python
from nylas_python_sdk.models.inline_object59 import InlineObject59

# TODO update the JSON string below
json = "{}"
# create an instance of InlineObject59 from a JSON string
inline_object59_instance = InlineObject59.from_json(json)
# print the JSON string representation of the object
print(InlineObject59.to_json())

# convert the object into a dict
inline_object59_dict = inline_object59_instance.to_dict()
# create an instance of InlineObject59 from a dict
inline_object59_from_dict = InlineObject59.from_dict(inline_object59_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


