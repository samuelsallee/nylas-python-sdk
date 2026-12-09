# InlineObject97


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**request_id** | **str** | The ID of the request. | 
**data** | [**BookingConfirmedData**](BookingConfirmedData.md) |  | 

## Example

```python
from nylas_python_sdk.models.inline_object97 import InlineObject97

# TODO update the JSON string below
json = "{}"
# create an instance of InlineObject97 from a JSON string
inline_object97_instance = InlineObject97.from_json(json)
# print the JSON string representation of the object
print(InlineObject97.to_json())

# convert the object into a dict
inline_object97_dict = inline_object97_instance.to_dict()
# create an instance of InlineObject97 from a dict
inline_object97_from_dict = InlineObject97.from_dict(inline_object97_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


