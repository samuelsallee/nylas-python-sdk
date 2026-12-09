# BatchEventOperation


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**method** | **str** | The operation to run. | 
**event_id** | **str** | The ID of the event to update or delete. Required for &#x60;update&#x60; and &#x60;delete&#x60;. Nylas ignores it for &#x60;create&#x60;. An &#x60;event_id&#x60; can appear in only one operation, and can&#39;t contain &#x60;/&#x60;, &#x60;?&#x60;, &#x60;#&#x60;, &#x60;%&#x60;, &#x60;\\&#x60;, whitespace, or control characters. | [optional] 
**body** | **str** | The event to create, or the fields to update. Required for &#x60;create&#x60; and &#x60;update&#x60;. It takes the same fields as the request body of [Create an event](/docs/reference/api/events/create-event/) for &#x60;create&#x60;, and of [Update an event](/docs/reference/api/events/put-events-id/) for &#x60;update&#x60;. | [optional] 

## Example

```python
from nylas_python_sdk.models.batch_event_operation import BatchEventOperation

# TODO update the JSON string below
json = "{}"
# create an instance of BatchEventOperation from a JSON string
batch_event_operation_instance = BatchEventOperation.from_json(json)
# print the JSON string representation of the object
print(BatchEventOperation.to_json())

# convert the object into a dict
batch_event_operation_dict = batch_event_operation_instance.to_dict()
# create an instance of BatchEventOperation from a dict
batch_event_operation_from_dict = BatchEventOperation.from_dict(batch_event_operation_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


