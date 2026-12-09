# InlineObject81


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**request_id** | **str** | The ID of the request. | 
**data** | [**InlineObject81Data**](InlineObject81Data.md) |  | 

## Example

```python
from nylas_python_sdk.models.inline_object81 import InlineObject81

# TODO update the JSON string below
json = "{}"
# create an instance of InlineObject81 from a JSON string
inline_object81_instance = InlineObject81.from_json(json)
# print the JSON string representation of the object
print(InlineObject81.to_json())

# convert the object into a dict
inline_object81_dict = inline_object81_instance.to_dict()
# create an instance of InlineObject81 from a dict
inline_object81_from_dict = InlineObject81.from_dict(inline_object81_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


