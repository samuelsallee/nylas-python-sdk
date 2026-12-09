# InlineObject34


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**request_id** | **str** | The request ID. | 
**data** | [**List[Schedules]**](Schedules.md) | The scheduled messages. Empty when the grant has no scheduled messages. | 

## Example

```python
from nylas_python_sdk.models.inline_object34 import InlineObject34

# TODO update the JSON string below
json = "{}"
# create an instance of InlineObject34 from a JSON string
inline_object34_instance = InlineObject34.from_json(json)
# print the JSON string representation of the object
print(InlineObject34.to_json())

# convert the object into a dict
inline_object34_dict = inline_object34_instance.to_dict()
# create an instance of InlineObject34 from a dict
inline_object34_from_dict = InlineObject34.from_dict(inline_object34_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


