# InlineObject48


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**request_id** | **str** | The request ID. | [optional] 
**data** | [**AttachmentMetadata**](AttachmentMetadata.md) |  | [optional] 

## Example

```python
from nylas_python_sdk.models.inline_object48 import InlineObject48

# TODO update the JSON string below
json = "{}"
# create an instance of InlineObject48 from a JSON string
inline_object48_instance = InlineObject48.from_json(json)
# print the JSON string representation of the object
print(InlineObject48.to_json())

# convert the object into a dict
inline_object48_dict = inline_object48_instance.to_dict()
# create an instance of InlineObject48 from a dict
inline_object48_from_dict = InlineObject48.from_dict(inline_object48_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


