# TrackingMessage

Opens and link clicks for one message.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**message_id** | **str** | The ID of the message. | [optional] 
**thread_id** | **str** | The Agent Account thread the message belongs to. Empty for a transactional send. | [optional] 
**grant_id** | **str** | The Agent Account grant that sent the message. Empty for a transactional send. | [optional] 
**var_from** | **str** | The email address the message was sent from. | [optional] 
**sending_domain** | **str** | The domain the message was sent from. | [optional] 
**label** | **str** | The &#x60;tracking_options.label&#x60; you set when you sent the message. Empty until the message has at least one open or click. | [optional] 
**tracking** | [**TrackingMessageTracking**](TrackingMessageTracking.md) |  | [optional] 
**opens** | [**TrackingMessageOpens**](TrackingMessageOpens.md) |  | [optional] 
**clicks** | [**TrackingMessageClicks**](TrackingMessageClicks.md) |  | [optional] 
**events** | [**List[TrackingMessageEventsInner]**](TrackingMessageEventsInner.md) | The 100 most recent opens and clicks, newest first. The totals count every open and click. | [optional] 

## Example

```python
from nylas_python_sdk.models.tracking_message import TrackingMessage

# TODO update the JSON string below
json = "{}"
# create an instance of TrackingMessage from a JSON string
tracking_message_instance = TrackingMessage.from_json(json)
# print the JSON string representation of the object
print(TrackingMessage.to_json())

# convert the object into a dict
tracking_message_dict = tracking_message_instance.to_dict()
# create an instance of TrackingMessage from a dict
tracking_message_from_dict = TrackingMessage.from_dict(tracking_message_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


