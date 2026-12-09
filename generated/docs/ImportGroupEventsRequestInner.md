# ImportGroupEventsRequestInner


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**calendar_id** | **str** | The ID of the calendar to access. | 
**capacity** | **int** | The maximum number of attendees allowed in the event. | 
**event_id** | **str** | ID of the event to import. | 
**exceptions** | [**List[ImportGroupEventsRequestInnerExceptionsInner]**](ImportGroupEventsRequestInnerExceptionsInner.md) | An array of events to create exceptions for. | [optional] 
**participants** | [**List[ImportGroupEventsRequestInnerExceptionsInnerParticipantsInner]**](ImportGroupEventsRequestInnerExceptionsInnerParticipantsInner.md) | An array of participants to include in the event booking. If you don&#39;t specify at least one participant, Nylas uses the event organizer instead. | [optional] 

## Example

```python
from nylas_python_sdk.models.import_group_events_request_inner import ImportGroupEventsRequestInner

# TODO update the JSON string below
json = "{}"
# create an instance of ImportGroupEventsRequestInner from a JSON string
import_group_events_request_inner_instance = ImportGroupEventsRequestInner.from_json(json)
# print the JSON string representation of the object
print(ImportGroupEventsRequestInner.to_json())

# convert the object into a dict
import_group_events_request_inner_dict = import_group_events_request_inner_instance.to_dict()
# create an instance of ImportGroupEventsRequestInner from a dict
import_group_events_request_inner_from_dict = ImportGroupEventsRequestInner.from_dict(import_group_events_request_inner_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


