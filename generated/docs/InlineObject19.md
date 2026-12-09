# InlineObject19


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**data** | [**List[InlineObject19DataInner]**](InlineObject19DataInner.md) | The list of Pub/Sub channels. This is &#x60;null&#x60; when the application has no Pub/Sub channels. | [optional] 
**request_id** | **str** | The unique ID of the request that generated this response. | [optional] 

## Example

```python
from nylas_python_sdk.models.inline_object19 import InlineObject19

# TODO update the JSON string below
json = "{}"
# create an instance of InlineObject19 from a JSON string
inline_object19_instance = InlineObject19.from_json(json)
# print the JSON string representation of the object
print(InlineObject19.to_json())

# convert the object into a dict
inline_object19_dict = inline_object19_instance.to_dict()
# create an instance of InlineObject19 from a dict
inline_object19_from_dict = InlineObject19.from_dict(inline_object19_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


