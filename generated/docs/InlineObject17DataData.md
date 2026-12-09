# InlineObject17DataData

The notification data. The contents depend on the trigger type. See the [notification schemas](/docs/reference/notifications/) for details.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**application_id** | **str** | The ID of the Nylas application. | [optional] 
**object** | **str** | The object that the notification describes. | [optional] 

## Example

```python
from nylas_python_sdk.models.inline_object17_data_data import InlineObject17DataData

# TODO update the JSON string below
json = "{}"
# create an instance of InlineObject17DataData from a JSON string
inline_object17_data_data_instance = InlineObject17DataData.from_json(json)
# print the JSON string representation of the object
print(InlineObject17DataData.to_json())

# convert the object into a dict
inline_object17_data_data_dict = inline_object17_data_data_instance.to_dict()
# create an instance of InlineObject17DataData from a dict
inline_object17_data_data_from_dict = InlineObject17DataData.from_dict(inline_object17_data_data_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


