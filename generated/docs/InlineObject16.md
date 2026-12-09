# InlineObject16


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**data** | [**InlineObject16Data**](InlineObject16Data.md) |  | [optional] 
**request_id** | **str** | The request ID for each request. | [optional] 

## Example

```python
from nylas_python_sdk.models.inline_object16 import InlineObject16

# TODO update the JSON string below
json = "{}"
# create an instance of InlineObject16 from a JSON string
inline_object16_instance = InlineObject16.from_json(json)
# print the JSON string representation of the object
print(InlineObject16.to_json())

# convert the object into a dict
inline_object16_dict = inline_object16_instance.to_dict()
# create an instance of InlineObject16 from a dict
inline_object16_from_dict = InlineObject16.from_dict(inline_object16_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


