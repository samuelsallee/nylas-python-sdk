# InlineObject69


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**request_id** | **str** | The request ID. | [optional] 
**data** | [**List[StandaloneNotetaker]**](StandaloneNotetaker.md) |  | [optional] 
**next_cursor** | **str** | A cursor pointing to the next page of results for the request. | [optional] 
**prev_cursor** | **str** | A cursor pointing to the previous page of results for the request. | [optional] 

## Example

```python
from nylas_python_sdk.models.inline_object69 import InlineObject69

# TODO update the JSON string below
json = "{}"
# create an instance of InlineObject69 from a JSON string
inline_object69_instance = InlineObject69.from_json(json)
# print the JSON string representation of the object
print(InlineObject69.to_json())

# convert the object into a dict
inline_object69_dict = inline_object69_instance.to_dict()
# create an instance of InlineObject69 from a dict
inline_object69_from_dict = InlineObject69.from_dict(inline_object69_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


