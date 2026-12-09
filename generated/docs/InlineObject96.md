# InlineObject96


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**request_id** | **str** | The request ID. | [optional] 
**data** | [**Booking**](Booking.md) |  | [optional] 

## Example

```python
from nylas_python_sdk.models.inline_object96 import InlineObject96

# TODO update the JSON string below
json = "{}"
# create an instance of InlineObject96 from a JSON string
inline_object96_instance = InlineObject96.from_json(json)
# print the JSON string representation of the object
print(InlineObject96.to_json())

# convert the object into a dict
inline_object96_dict = inline_object96_instance.to_dict()
# create an instance of InlineObject96 from a dict
inline_object96_from_dict = InlineObject96.from_dict(inline_object96_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


