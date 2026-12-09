# SendMessageRecipientsInnerEventsInner


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**id** | **str** | The ID of the event. | [optional] 
**event_type** | **str** | What happened. | [optional] 
**timestamp** | **int** | When the event happened, as a Unix timestamp in seconds. | [optional] 
**bounce_class** | **str** | For a bounce, whether it&#39;s permanent, temporary, or unclassified. | [optional] 
**reason** | **str** | A short summary of why the event happened. Empty for &#x60;accepted&#x60;. | [optional] 
**detail** | [**Detail**](Detail.md) |  | [optional] 

## Example

```python
from nylas_python_sdk.models.send_message_recipients_inner_events_inner import SendMessageRecipientsInnerEventsInner

# TODO update the JSON string below
json = "{}"
# create an instance of SendMessageRecipientsInnerEventsInner from a JSON string
send_message_recipients_inner_events_inner_instance = SendMessageRecipientsInnerEventsInner.from_json(json)
# print the JSON string representation of the object
print(SendMessageRecipientsInnerEventsInner.to_json())

# convert the object into a dict
send_message_recipients_inner_events_inner_dict = send_message_recipients_inner_events_inner_instance.to_dict()
# create an instance of SendMessageRecipientsInnerEventsInner from a dict
send_message_recipients_inner_events_inner_from_dict = SendMessageRecipientsInnerEventsInner.from_dict(send_message_recipients_inner_events_inner_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


