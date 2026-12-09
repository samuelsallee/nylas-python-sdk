# InlineObject88


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**request_id** | **str** | The request ID. | [optional] 
**data** | [**GroupConfiguration1AllOfData**](GroupConfiguration1AllOfData.md) |  | [optional] 

## Example

```python
from nylas_python_sdk.models.inline_object88 import InlineObject88

# TODO update the JSON string below
json = "{}"
# create an instance of InlineObject88 from a JSON string
inline_object88_instance = InlineObject88.from_json(json)
# print the JSON string representation of the object
print(InlineObject88.to_json())

# convert the object into a dict
inline_object88_dict = inline_object88_instance.to_dict()
# create an instance of InlineObject88 from a dict
inline_object88_from_dict = InlineObject88.from_dict(inline_object88_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


