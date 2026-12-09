# InlineObject75


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**request_id** | **str** | The ID of the request. | [optional] 
**data** | [**InlineObject75Data**](InlineObject75Data.md) |  | [optional] 

## Example

```python
from nylas_python_sdk.models.inline_object75 import InlineObject75

# TODO update the JSON string below
json = "{}"
# create an instance of InlineObject75 from a JSON string
inline_object75_instance = InlineObject75.from_json(json)
# print the JSON string representation of the object
print(InlineObject75.to_json())

# convert the object into a dict
inline_object75_dict = inline_object75_instance.to_dict()
# create an instance of InlineObject75 from a dict
inline_object75_from_dict = InlineObject75.from_dict(inline_object75_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


