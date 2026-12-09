# InlineObject98


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**request_id** | **str** | The request ID. | [optional] 
**data** | [**InlineObject98AllOfData**](InlineObject98AllOfData.md) |  | [optional] 

## Example

```python
from nylas_python_sdk.models.inline_object98 import InlineObject98

# TODO update the JSON string below
json = "{}"
# create an instance of InlineObject98 from a JSON string
inline_object98_instance = InlineObject98.from_json(json)
# print the JSON string representation of the object
print(InlineObject98.to_json())

# convert the object into a dict
inline_object98_dict = inline_object98_instance.to_dict()
# create an instance of InlineObject98 from a dict
inline_object98_from_dict = InlineObject98.from_dict(inline_object98_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


