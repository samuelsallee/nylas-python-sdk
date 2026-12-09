# InlineObject27


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**data** | [**InlineObject27Data**](InlineObject27Data.md) |  | [optional] 
**request_id** | **str** | The unique ID of the request that generated this response. | [optional] 

## Example

```python
from nylas_python_sdk.models.inline_object27 import InlineObject27

# TODO update the JSON string below
json = "{}"
# create an instance of InlineObject27 from a JSON string
inline_object27_instance = InlineObject27.from_json(json)
# print the JSON string representation of the object
print(InlineObject27.to_json())

# convert the object into a dict
inline_object27_dict = inline_object27_instance.to_dict()
# create an instance of InlineObject27 from a dict
inline_object27_from_dict = InlineObject27.from_dict(inline_object27_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


