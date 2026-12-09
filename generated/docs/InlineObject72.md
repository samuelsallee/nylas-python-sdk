# InlineObject72


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**request_id** | **str** | The request ID. | [optional] 
**data** | [**List[Configuration]**](Configuration.md) | The configurations. When there are no configurations to return, the response doesn&#39;t include &#x60;data&#x60;. | [optional] 

## Example

```python
from nylas_python_sdk.models.inline_object72 import InlineObject72

# TODO update the JSON string below
json = "{}"
# create an instance of InlineObject72 from a JSON string
inline_object72_instance = InlineObject72.from_json(json)
# print the JSON string representation of the object
print(InlineObject72.to_json())

# convert the object into a dict
inline_object72_dict = inline_object72_instance.to_dict()
# create an instance of InlineObject72 from a dict
inline_object72_from_dict = InlineObject72.from_dict(inline_object72_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


