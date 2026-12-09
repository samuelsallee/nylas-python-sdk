# TrackingMessageClicks

Link clicks in the message.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**total** | **int** | The number of clicks on any link, including repeat clicks. | [optional] 
**first_at** | **int** | When a link was first clicked, as a Unix timestamp in seconds. &#x60;null&#x60; if no link has been clicked. | [optional] 
**last_at** | **int** | When a link was last clicked, as a Unix timestamp in seconds. &#x60;null&#x60; if no link has been clicked. | [optional] 
**links** | [**List[TrackingMessageClicksLinksInner]**](TrackingMessageClicksLinksInner.md) | Clicks per link, in the order the links appear in the message. | [optional] 

## Example

```python
from nylas_python_sdk.models.tracking_message_clicks import TrackingMessageClicks

# TODO update the JSON string below
json = "{}"
# create an instance of TrackingMessageClicks from a JSON string
tracking_message_clicks_instance = TrackingMessageClicks.from_json(json)
# print the JSON string representation of the object
print(TrackingMessageClicks.to_json())

# convert the object into a dict
tracking_message_clicks_dict = tracking_message_clicks_instance.to_dict()
# create an instance of TrackingMessageClicks from a dict
tracking_message_clicks_from_dict = TrackingMessageClicks.from_dict(tracking_message_clicks_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


