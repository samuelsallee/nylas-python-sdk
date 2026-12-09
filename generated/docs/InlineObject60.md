# InlineObject60


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**request_id** | **str** | The request ID. | [optional] 
**data** | [**ContactWithPicture**](ContactWithPicture.md) |  | [optional] 

## Example

```python
from nylas_python_sdk.models.inline_object60 import InlineObject60

# TODO update the JSON string below
json = "{}"
# create an instance of InlineObject60 from a JSON string
inline_object60_instance = InlineObject60.from_json(json)
# print the JSON string representation of the object
print(InlineObject60.to_json())

# convert the object into a dict
inline_object60_dict = inline_object60_instance.to_dict()
# create an instance of InlineObject60 from a dict
inline_object60_from_dict = InlineObject60.from_dict(inline_object60_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


