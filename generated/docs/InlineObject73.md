# InlineObject73


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**request_id** | **str** | The request ID. | [optional] 
**data** | [**Configuration**](Configuration.md) |  | [optional] 

## Example

```python
from nylas_python_sdk.models.inline_object73 import InlineObject73

# TODO update the JSON string below
json = "{}"
# create an instance of InlineObject73 from a JSON string
inline_object73_instance = InlineObject73.from_json(json)
# print the JSON string representation of the object
print(InlineObject73.to_json())

# convert the object into a dict
inline_object73_dict = inline_object73_instance.to_dict()
# create an instance of InlineObject73 from a dict
inline_object73_from_dict = InlineObject73.from_dict(inline_object73_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


