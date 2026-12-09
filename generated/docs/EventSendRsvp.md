# EventSendRsvp


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**status** | **str** | A participant&#39;s RSVP status for the event. | [optional] 

## Example

```python
from nylas_python_sdk.models.event_send_rsvp import EventSendRsvp

# TODO update the JSON string below
json = "{}"
# create an instance of EventSendRsvp from a JSON string
event_send_rsvp_instance = EventSendRsvp.from_json(json)
# print the JSON string representation of the object
print(EventSendRsvp.to_json())

# convert the object into a dict
event_send_rsvp_dict = event_send_rsvp_instance.to_dict()
# create an instance of EventSendRsvp from a dict
event_send_rsvp_from_dict = EventSendRsvp.from_dict(event_send_rsvp_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


