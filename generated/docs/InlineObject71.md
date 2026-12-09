# InlineObject71


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**request_id** | **str** | The request ID. | [optional] 
**data** | [**InlineObject71AllOfData**](InlineObject71AllOfData.md) |  | [optional] 

## Example

```python
from nylas_python_sdk.models.inline_object71 import InlineObject71

# TODO update the JSON string below
json = "{}"
# create an instance of InlineObject71 from a JSON string
inline_object71_instance = InlineObject71.from_json(json)
# print the JSON string representation of the object
print(InlineObject71.to_json())

# convert the object into a dict
inline_object71_dict = inline_object71_instance.to_dict()
# create an instance of InlineObject71 from a dict
inline_object71_from_dict = InlineObject71.from_dict(inline_object71_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


