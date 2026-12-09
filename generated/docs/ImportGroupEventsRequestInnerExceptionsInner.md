# ImportGroupEventsRequestInnerExceptionsInner


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**capacity** | **int** | The maximum number of attendees allowed in the event. You must specify a &#x60;capacity&#x60; for all events in &#x60;exceptions&#x60;. | 
**event_id** | **str** | ID of the event to create an exception for. | 
**participants** | [**List[ImportGroupEventsRequestInnerExceptionsInnerParticipantsInner]**](ImportGroupEventsRequestInnerExceptionsInnerParticipantsInner.md) | An array of participants to include in the exception. If you don&#39;t specify at least one participant, Nylas uses the event organizer instead. | [optional] 

## Example

```python
from nylas_python_sdk.models.import_group_events_request_inner_exceptions_inner import ImportGroupEventsRequestInnerExceptionsInner

# TODO update the JSON string below
json = "{}"
# create an instance of ImportGroupEventsRequestInnerExceptionsInner from a JSON string
import_group_events_request_inner_exceptions_inner_instance = ImportGroupEventsRequestInnerExceptionsInner.from_json(json)
# print the JSON string representation of the object
print(ImportGroupEventsRequestInnerExceptionsInner.to_json())

# convert the object into a dict
import_group_events_request_inner_exceptions_inner_dict = import_group_events_request_inner_exceptions_inner_instance.to_dict()
# create an instance of ImportGroupEventsRequestInnerExceptionsInner from a dict
import_group_events_request_inner_exceptions_inner_from_dict = ImportGroupEventsRequestInnerExceptionsInner.from_dict(import_group_events_request_inner_exceptions_inner_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


