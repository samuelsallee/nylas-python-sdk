# EventBatchResult


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**status** | **int** | The HTTP status code for this operation. It&#39;s the status the single-event request would return. | 
**data** | [**EventCommon**](EventCommon.md) | The event that the operation created or updated. Not returned for a &#x60;delete&#x60; operation or a failed operation. | [optional] 
**error** | [**EventBatchResultError**](EventBatchResultError.md) |  | [optional] 
**retry_after** | **float** | The number of seconds to wait before you retry the operation. Returned only on a failed operation, when the provider rate-limited the request and gave a wait time. Can be &#x60;0&#x60;. | [optional] 
**provider_event_created** | **bool** | Returned as &#x60;true&#x60; only on a failed &#x60;create&#x60; operation, when the provider created the event before a later step failed. Don&#39;t retry the operation, because a retry creates a duplicate event. | [optional] 

## Example

```python
from nylas_python_sdk.models.event_batch_result import EventBatchResult

# TODO update the JSON string below
json = "{}"
# create an instance of EventBatchResult from a JSON string
event_batch_result_instance = EventBatchResult.from_json(json)
# print the JSON string representation of the object
print(EventBatchResult.to_json())

# convert the object into a dict
event_batch_result_dict = event_batch_result_instance.to_dict()
# create an instance of EventBatchResult from a dict
event_batch_result_from_dict = EventBatchResult.from_dict(event_batch_result_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


