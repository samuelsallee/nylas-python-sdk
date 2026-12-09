# InlineObject49


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**request_id** | **str** | The request ID. | [optional] 
**data** | [**List[CalendarCommon]**](CalendarCommon.md) |  | [optional] 
**next_cursor** | **str** | A cursor pointing to the next page of results for the request. | [optional] 

## Example

```python
from nylas_python_sdk.models.inline_object49 import InlineObject49

# TODO update the JSON string below
json = "{}"
# create an instance of InlineObject49 from a JSON string
inline_object49_instance = InlineObject49.from_json(json)
# print the JSON string representation of the object
print(InlineObject49.to_json())

# convert the object into a dict
inline_object49_dict = inline_object49_instance.to_dict()
# create an instance of InlineObject49 from a dict
inline_object49_from_dict = InlineObject49.from_dict(inline_object49_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


