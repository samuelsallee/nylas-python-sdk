# InlineObject35


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**request_id** | **str** | The request ID. | 
**data** | [**Schedules**](Schedules.md) |  | 

## Example

```python
from nylas_python_sdk.models.inline_object35 import InlineObject35

# TODO update the JSON string below
json = "{}"
# create an instance of InlineObject35 from a JSON string
inline_object35_instance = InlineObject35.from_json(json)
# print the JSON string representation of the object
print(InlineObject35.to_json())

# convert the object into a dict
inline_object35_dict = inline_object35_instance.to_dict()
# create an instance of InlineObject35 from a dict
inline_object35_from_dict = InlineObject35.from_dict(inline_object35_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


