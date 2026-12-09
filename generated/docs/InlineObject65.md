# InlineObject65


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**request_id** | **str** | The request ID. | [optional] 
**data** | [**InlineObject65AllOfData**](InlineObject65AllOfData.md) |  | [optional] 

## Example

```python
from nylas_python_sdk.models.inline_object65 import InlineObject65

# TODO update the JSON string below
json = "{}"
# create an instance of InlineObject65 from a JSON string
inline_object65_instance = InlineObject65.from_json(json)
# print the JSON string representation of the object
print(InlineObject65.to_json())

# convert the object into a dict
inline_object65_dict = inline_object65_instance.to_dict()
# create an instance of InlineObject65 from a dict
inline_object65_from_dict = InlineObject65.from_dict(inline_object65_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


