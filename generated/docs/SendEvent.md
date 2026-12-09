# SendEvent

One thing that happened to a message for one recipient.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**id** | **str** | The ID of the event. | [optional] 
**event_type** | **str** | What happened. &#x60;accepted&#x60; means Nylas accepted the message for delivery. &#x60;delivered&#x60; means the recipient&#39;s mail server accepted it. &#x60;bounced&#x60; means it wasn&#39;t delivered. &#x60;complaint&#x60; means the recipient marked it as spam. &#x60;rejected&#x60; means Nylas didn&#39;t send it because of bad content. | [optional] 
**bounce_class** | **str** | For a bounce, whether it&#39;s permanent (&#x60;hard&#x60;), temporary (&#x60;soft&#x60;), or unclassified (&#x60;undetermined&#x60;). Stop sending to addresses that hard-bounce. | [optional] 
**timestamp** | **int** | When the event happened, as a Unix timestamp in seconds. | [optional] 
**application_id** | **str** | The ID of your Nylas application. | [optional] 
**grant_id** | **str** | The Agent Account grant that sent the message. Empty for a transactional send. | [optional] 
**message_id** | **str** | The ID of the message. | [optional] 
**thread_id** | **str** | The Agent Account thread the message belongs to. Empty for a transactional send. | [optional] 
**var_from** | **str** | The email address the message was sent from. | [optional] 
**sending_domain** | **str** | The domain the message was sent from. | [optional] 
**recipient** | **str** | The recipient&#39;s email address. | [optional] 
**recipient_domain** | **str** | The recipient&#39;s domain. | [optional] 
**subject** | **str** | The message subject. | [optional] 
**reason** | **str** | A short summary of why the event happened, such as the bounce subtype and status code, the SMTP response for a delivery, or the feedback type for a complaint. Empty for &#x60;accepted&#x60;. | [optional] 
**detail** | [**Detail**](Detail.md) |  | [optional] 

## Example

```python
from nylas_python_sdk.models.send_event import SendEvent

# TODO update the JSON string below
json = "{}"
# create an instance of SendEvent from a JSON string
send_event_instance = SendEvent.from_json(json)
# print the JSON string representation of the object
print(SendEvent.to_json())

# convert the object into a dict
send_event_dict = send_event_instance.to_dict()
# create an instance of SendEvent from a dict
send_event_from_dict = SendEvent.from_dict(send_event_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


