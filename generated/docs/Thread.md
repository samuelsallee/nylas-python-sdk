# Thread


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**grant_id** | **str** | The ID of grant for the connected user. | [optional] [readonly] 
**id** | **str** | A globally unique object identifier for Microsoft accounts. An email address for Google accounts. | [optional] 
**object** | **str** | The type of object (in this case, &#x60;thread&#x60;). | [optional] 
**latest_draft_or_message** | [**Message**](Message.md) | The latest message or draft in the thread. | [optional] 
**has_attachments** | **bool** | When &#x60;true&#x60;, indicates that the message has attachments. | [optional] 
**has_drafts** | **bool** | When &#x60;true&#x60;, indicates that the message is a draft. | [optional] 
**earliest_message_date** | **int** | The date when the earliest or first message in the thread was sent or received, in seconds using the Unix timestamp format. | [optional] 
**latest_message_date** | **int** | (Agent Accounts only) The date when the most recent message in the thread was sent or received, in seconds using the Unix timestamp format. | [optional] 
**latest_message_received_date** | **int** | The date when the most recent incoming message in the thread was received, in seconds using the Unix timestamp format. If the thread has no received messages, Agent Accounts return &#x60;0&#x60; and other providers omit this field. | [optional] 
**latest_message_sent_date** | **int** | The date when the most recent outgoing message in the thread was sent, in seconds using the Unix timestamp format. If the thread has no sent messages, Agent Accounts return &#x60;0&#x60; and other providers omit this field. | [optional] 
**participants** | [**List[ThreadParticipantsInner]**](ThreadParticipantsInner.md) | A sub-object that contains the names and email addresses of all participants in the thread. | [optional] 
**snippet** | **str** | A short snippet (the first 100 characters, with HTML tags removed) of the body of the last received message. This is useful for displaying a preview of a message. | [optional] 
**starred** | **bool** | When &#x60;true&#x60;, indicates that the thread is starred. For EWS, this is only supported for Microsoft Exchange 2010 or later. | [optional] 
**subject** | **str** | The subject line of the thread. | [optional] 
**unread** | **bool** | When &#x60;false&#x60;, indicates that all messages in the thread have been read. | [optional] 
**message_ids** | **List[str]** | An array of IDs for all messages in the thread. | [optional] 
**draft_ids** | **List[str]** | An array of IDs for all drafts in the thread. For Google, this can be &#x60;null&#x60;. | [optional] 
**folders** | **List[str]** | An array of folder IDs for all folders that the messages in the thread appear in.  Microsoft messages can only be in one folder at a time. Google messages can be in multiple folders. | [optional] 

## Example

```python
from nylas_python_sdk.models.thread import Thread

# TODO update the JSON string below
json = "{}"
# create an instance of Thread from a JSON string
thread_instance = Thread.from_json(json)
# print the JSON string representation of the object
print(Thread.to_json())

# convert the object into a dict
thread_dict = thread_instance.to_dict()
# create an instance of Thread from a dict
thread_from_dict = Thread.from_dict(thread_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


