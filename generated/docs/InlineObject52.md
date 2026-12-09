# InlineObject52


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**request_id** | **str** | The request ID. | [optional] 
**data** | [**List[InlineObject52DataInner]**](InlineObject52DataInner.md) | An array of free/busy schedules. Nylas returns one free/busy schedule for each email address specified in the request. | [optional] 

## Example

```python
from nylas_python_sdk.models.inline_object52 import InlineObject52

# TODO update the JSON string below
json = "{}"
# create an instance of InlineObject52 from a JSON string
inline_object52_instance = InlineObject52.from_json(json)
# print the JSON string representation of the object
print(InlineObject52.to_json())

# convert the object into a dict
inline_object52_dict = inline_object52_instance.to_dict()
# create an instance of InlineObject52 from a dict
inline_object52_from_dict = InlineObject52.from_dict(inline_object52_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


