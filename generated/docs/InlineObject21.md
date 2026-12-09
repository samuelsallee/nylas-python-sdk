# InlineObject21


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**data** | [**InlineObject21Data**](InlineObject21Data.md) |  | [optional] 
**request_id** | **str** | The unique ID of the request that generated this response. | [optional] 

## Example

```python
from nylas_python_sdk.models.inline_object21 import InlineObject21

# TODO update the JSON string below
json = "{}"
# create an instance of InlineObject21 from a JSON string
inline_object21_instance = InlineObject21.from_json(json)
# print the JSON string representation of the object
print(InlineObject21.to_json())

# convert the object into a dict
inline_object21_dict = inline_object21_instance.to_dict()
# create an instance of InlineObject21 from a dict
inline_object21_from_dict = InlineObject21.from_dict(inline_object21_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


