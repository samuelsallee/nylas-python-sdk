# InlineObject78


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**request_id** | **str** | The ID of the request. | 
**data** | [**Template**](Template.md) |  | 

## Example

```python
from nylas_python_sdk.models.inline_object78 import InlineObject78

# TODO update the JSON string below
json = "{}"
# create an instance of InlineObject78 from a JSON string
inline_object78_instance = InlineObject78.from_json(json)
# print the JSON string representation of the object
print(InlineObject78.to_json())

# convert the object into a dict
inline_object78_dict = inline_object78_instance.to_dict()
# create an instance of InlineObject78 from a dict
inline_object78_from_dict = InlineObject78.from_dict(inline_object78_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


