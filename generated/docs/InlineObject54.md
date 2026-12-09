# InlineObject54


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**request_id** | **str** | The request ID. | [optional] 
**data** | [**EventCommon**](EventCommon.md) |  | [optional] 

## Example

```python
from nylas_python_sdk.models.inline_object54 import InlineObject54

# TODO update the JSON string below
json = "{}"
# create an instance of InlineObject54 from a JSON string
inline_object54_instance = InlineObject54.from_json(json)
# print the JSON string representation of the object
print(InlineObject54.to_json())

# convert the object into a dict
inline_object54_dict = inline_object54_instance.to_dict()
# create an instance of InlineObject54 from a dict
inline_object54_from_dict = InlineObject54.from_dict(inline_object54_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


