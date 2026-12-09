# InlineObject17Data

An example notification for the trigger type, in the same format that Nylas sends to your destination.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**specversion** | **str** | The CloudEvents specification version. | [optional] 
**type** | **str** | The trigger type of the notification. | [optional] 
**source** | **str** | The source of the notification. | [optional] 
**id** | **str** | The ID of the notification. | [optional] 
**time** | **int** | The time of the notification, represented as a Unix timestamp in seconds. | [optional] 
**webhook_delivery_attempt** | **int** | The delivery attempt number. | [optional] 
**data** | [**InlineObject17DataData**](InlineObject17DataData.md) |  | [optional] 

## Example

```python
from nylas_python_sdk.models.inline_object17_data import InlineObject17Data

# TODO update the JSON string below
json = "{}"
# create an instance of InlineObject17Data from a JSON string
inline_object17_data_instance = InlineObject17Data.from_json(json)
# print the JSON string representation of the object
print(InlineObject17Data.to_json())

# convert the object into a dict
inline_object17_data_dict = inline_object17_data_instance.to_dict()
# create an instance of InlineObject17Data from a dict
inline_object17_data_from_dict = InlineObject17Data.from_dict(inline_object17_data_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


