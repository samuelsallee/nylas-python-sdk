# InlineObject26


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**data** | [**List[InlineObject26DataInner]**](InlineObject26DataInner.md) | The list of Amazon SNS channels. This is &#x60;null&#x60; when the application has no Amazon SNS channels. | [optional] 
**request_id** | **str** | The unique ID of the request that generated this response. | [optional] 

## Example

```python
from nylas_python_sdk.models.inline_object26 import InlineObject26

# TODO update the JSON string below
json = "{}"
# create an instance of InlineObject26 from a JSON string
inline_object26_instance = InlineObject26.from_json(json)
# print the JSON string representation of the object
print(InlineObject26.to_json())

# convert the object into a dict
inline_object26_dict = inline_object26_instance.to_dict()
# create an instance of InlineObject26 from a dict
inline_object26_from_dict = InlineObject26.from_dict(inline_object26_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


