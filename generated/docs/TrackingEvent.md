# TrackingEvent

One open or link click on a message.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**id** | **str** | The ID of the event. | [optional] 
**event_type** | **str** | Whether the message was opened or a link in it was clicked. | [optional] 
**timestamp** | **int** | When the open or click happened, as a Unix timestamp in seconds. | [optional] 
**application_id** | **str** | The ID of your Nylas application. | [optional] 
**grant_id** | **str** | The Agent Account grant that sent the message. Empty for a transactional send. | [optional] 
**message_id** | **str** | The ID of the message. | [optional] 
**thread_id** | **str** | The Agent Account thread the message belongs to. Empty for a transactional send. | [optional] 
**var_from** | **str** | The email address the message was sent from. | [optional] 
**sending_domain** | **str** | The domain the message was sent from. | [optional] 
**label** | **str** | The &#x60;tracking_options.label&#x60; you set when you sent the message. | [optional] 
**is_first** | **bool** | &#x60;true&#x60; for the first open, or the first click, recorded for the message. | [optional] 
**url** | **str** | For a click, the link that was clicked. | [optional] 
**link_index** | **int** | For a click, the position of the link in the message, starting at 0. | [optional] 
**ip** | **str** | The IP address the open or click came from. Can be a comma-separated list when the request passed through proxies. | [optional] 
**user_agent** | **str** | The user agent of the client that opened the message or clicked the link. | [optional] 

## Example

```python
from nylas_python_sdk.models.tracking_event import TrackingEvent

# TODO update the JSON string below
json = "{}"
# create an instance of TrackingEvent from a JSON string
tracking_event_instance = TrackingEvent.from_json(json)
# print the JSON string representation of the object
print(TrackingEvent.to_json())

# convert the object into a dict
tracking_event_dict = tracking_event_instance.to_dict()
# create an instance of TrackingEvent from a dict
tracking_event_from_dict = TrackingEvent.from_dict(tracking_event_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


