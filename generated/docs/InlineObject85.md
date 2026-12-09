# InlineObject85


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**request_id** | **str** | The ID of the request. | 
**data** | [**Workflow**](Workflow.md) |  | 

## Example

```python
from nylas_python_sdk.models.inline_object85 import InlineObject85

# TODO update the JSON string below
json = "{}"
# create an instance of InlineObject85 from a JSON string
inline_object85_instance = InlineObject85.from_json(json)
# print the JSON string representation of the object
print(InlineObject85.to_json())

# convert the object into a dict
inline_object85_dict = inline_object85_instance.to_dict()
# create an instance of InlineObject85 from a dict
inline_object85_from_dict = InlineObject85.from_dict(inline_object85_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


