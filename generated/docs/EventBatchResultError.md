# EventBatchResultError

The error for a failed operation. Not returned for a successful operation.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**type** | **str** | The error type. | [optional] 
**message** | **str** | The error message. | [optional] 
**provider_error** | **str** | The error from the provider. | [optional] 

## Example

```python
from nylas_python_sdk.models.event_batch_result_error import EventBatchResultError

# TODO update the JSON string below
json = "{}"
# create an instance of EventBatchResultError from a JSON string
event_batch_result_error_instance = EventBatchResultError.from_json(json)
# print the JSON string representation of the object
print(EventBatchResultError.to_json())

# convert the object into a dict
event_batch_result_error_dict = event_batch_result_error_instance.to_dict()
# create an instance of EventBatchResultError from a dict
event_batch_result_error_from_dict = EventBatchResultError.from_dict(event_batch_result_error_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


