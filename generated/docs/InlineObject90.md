# InlineObject90


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**request_id** | **str** | The request ID. | [optional] 
**data** | [**InlineObject89DataInnerEvent**](InlineObject89DataInnerEvent.md) |  | [optional] 

## Example

```python
from nylas_python_sdk.models.inline_object90 import InlineObject90

# TODO update the JSON string below
json = "{}"
# create an instance of InlineObject90 from a JSON string
inline_object90_instance = InlineObject90.from_json(json)
# print the JSON string representation of the object
print(InlineObject90.to_json())

# convert the object into a dict
inline_object90_dict = inline_object90_instance.to_dict()
# create an instance of InlineObject90 from a dict
inline_object90_from_dict = InlineObject90.from_dict(inline_object90_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


