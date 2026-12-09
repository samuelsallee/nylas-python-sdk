# TrackingMessageEventsInner


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**id** | **str** | The ID of the event. | [optional] 
**event_type** | **str** | Whether the message was opened or a link was clicked. | [optional] 
**timestamp** | **int** | When the open or click happened, as a Unix timestamp in seconds. | [optional] 
**is_first** | **bool** | &#x60;true&#x60; for the first open, or the first click, recorded for the message. | [optional] 
**url** | **str** | For a click, the link that was clicked. | [optional] 
**link_index** | **int** | For a click, the position of the link in the message, starting at 0. | [optional] 
**ip** | **str** | The IP address the open or click came from. Can be a comma-separated list when the request passed through proxies. | [optional] 
**user_agent** | **str** | The user agent of the client. | [optional] 

## Example

```python
from nylas_python_sdk.models.tracking_message_events_inner import TrackingMessageEventsInner

# TODO update the JSON string below
json = "{}"
# create an instance of TrackingMessageEventsInner from a JSON string
tracking_message_events_inner_instance = TrackingMessageEventsInner.from_json(json)
# print the JSON string representation of the object
print(TrackingMessageEventsInner.to_json())

# convert the object into a dict
tracking_message_events_inner_dict = tracking_message_events_inner_instance.to_dict()
# create an instance of TrackingMessageEventsInner from a dict
tracking_message_events_inner_from_dict = TrackingMessageEventsInner.from_dict(tracking_message_events_inner_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


