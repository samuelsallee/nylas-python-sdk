# InlineObject50


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**request_id** | **str** | The request ID. | [optional] 
**data** | [**Calendar**](Calendar.md) |  | [optional] 

## Example

```python
from nylas_python_sdk.models.inline_object50 import InlineObject50

# TODO update the JSON string below
json = "{}"
# create an instance of InlineObject50 from a JSON string
inline_object50_instance = InlineObject50.from_json(json)
# print the JSON string representation of the object
print(InlineObject50.to_json())

# convert the object into a dict
inline_object50_dict = inline_object50_instance.to_dict()
# create an instance of InlineObject50 from a dict
inline_object50_from_dict = InlineObject50.from_dict(inline_object50_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


