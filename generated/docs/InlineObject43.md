# InlineObject43


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**request_id** | **str** | The request ID. | [optional] 
**data** | [**Draft**](Draft.md) |  | [optional] 

## Example

```python
from nylas_python_sdk.models.inline_object43 import InlineObject43

# TODO update the JSON string below
json = "{}"
# create an instance of InlineObject43 from a JSON string
inline_object43_instance = InlineObject43.from_json(json)
# print the JSON string representation of the object
print(InlineObject43.to_json())

# convert the object into a dict
inline_object43_dict = inline_object43_instance.to_dict()
# create an instance of InlineObject43 from a dict
inline_object43_from_dict = InlineObject43.from_dict(inline_object43_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


