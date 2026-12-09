# InlineObject89


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**request_id** | **str** | The request ID. | [optional] 
**data** | [**List[InlineObject89DataInner]**](InlineObject89DataInner.md) | The list of events. This endpoint doesn&#39;t paginate results. | [optional] 

## Example

```python
from nylas_python_sdk.models.inline_object89 import InlineObject89

# TODO update the JSON string below
json = "{}"
# create an instance of InlineObject89 from a JSON string
inline_object89_instance = InlineObject89.from_json(json)
# print the JSON string representation of the object
print(InlineObject89.to_json())

# convert the object into a dict
inline_object89_dict = inline_object89_instance.to_dict()
# create an instance of InlineObject89 from a dict
inline_object89_from_dict = InlineObject89.from_dict(inline_object89_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


