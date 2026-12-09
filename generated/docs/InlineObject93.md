# InlineObject93


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**request_id** | **str** | The request ID. | [optional] 
**data** | [**InlineObject93AllOfData**](InlineObject93AllOfData.md) |  | [optional] 

## Example

```python
from nylas_python_sdk.models.inline_object93 import InlineObject93

# TODO update the JSON string below
json = "{}"
# create an instance of InlineObject93 from a JSON string
inline_object93_instance = InlineObject93.from_json(json)
# print the JSON string representation of the object
print(InlineObject93.to_json())

# convert the object into a dict
inline_object93_dict = inline_object93_instance.to_dict()
# create an instance of InlineObject93 from a dict
inline_object93_from_dict = InlineObject93.from_dict(inline_object93_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


