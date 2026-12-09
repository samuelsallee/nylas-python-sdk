# EventBatchRequest


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**operations** | [**List[BatchEventOperation]**](BatchEventOperation.md) | The operations to run. Nylas returns one result for each operation, in the same order. | 

## Example

```python
from nylas_python_sdk.models.event_batch_request import EventBatchRequest

# TODO update the JSON string below
json = "{}"
# create an instance of EventBatchRequest from a JSON string
event_batch_request_instance = EventBatchRequest.from_json(json)
# print the JSON string representation of the object
print(EventBatchRequest.to_json())

# convert the object into a dict
event_batch_request_dict = event_batch_request_instance.to_dict()
# create an instance of EventBatchRequest from a dict
event_batch_request_from_dict = EventBatchRequest.from_dict(event_batch_request_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


