# InlineObject81Data


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**body** | **str** | The rendered HTML body content with variables substituted. | 
**subject** | **str** | The rendered subject content with variables substituted. | 

## Example

```python
from nylas_python_sdk.models.inline_object81_data import InlineObject81Data

# TODO update the JSON string below
json = "{}"
# create an instance of InlineObject81Data from a JSON string
inline_object81_data_instance = InlineObject81Data.from_json(json)
# print the JSON string representation of the object
print(InlineObject81Data.to_json())

# convert the object into a dict
inline_object81_data_dict = inline_object81_data_instance.to_dict()
# create an instance of InlineObject81Data from a dict
inline_object81_data_from_dict = InlineObject81Data.from_dict(inline_object81_data_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


