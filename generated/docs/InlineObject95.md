# InlineObject95


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**request_id** | **str** | The request ID. | [optional] 
**data** | [**AvailabilityResponse**](AvailabilityResponse.md) |  | [optional] 

## Example

```python
from nylas_python_sdk.models.inline_object95 import InlineObject95

# TODO update the JSON string below
json = "{}"
# create an instance of InlineObject95 from a JSON string
inline_object95_instance = InlineObject95.from_json(json)
# print the JSON string representation of the object
print(InlineObject95.to_json())

# convert the object into a dict
inline_object95_dict = inline_object95_instance.to_dict()
# create an instance of InlineObject95 from a dict
inline_object95_from_dict = InlineObject95.from_dict(inline_object95_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


