# Counts

Message counts. Each message counts once per recipient, on the day it was sent.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**sent** | **int** | The number of messages Nylas accepted for delivery. | 
**delivered** | **int** | The number of messages the recipient&#39;s mail server accepted. | 
**bounced_hard** | **int** | The number of permanent bounces, such as an address that doesn&#39;t exist. Includes recipients on a suppression list. | 
**bounced_soft** | **int** | The number of temporary bounces, such as a full mailbox. | 
**bounced_undetermined** | **int** | The number of bounces the recipient&#39;s server didn&#39;t classify. | 
**rejected** | **int** | The number of messages Nylas didn&#39;t send because they contained a virus or other bad content. | 
**complaints** | **int** | The number of recipients who marked the message as spam. | 
**complaint_eligible** | **int** | The number of messages the complaint rate divides by: messages delivered to mailbox providers that report spam complaints back to senders. Deliveries to providers that don&#39;t, such as Gmail, aren&#39;t included. | 

## Example

```python
from nylas_python_sdk.models.counts import Counts

# TODO update the JSON string below
json = "{}"
# create an instance of Counts from a JSON string
counts_instance = Counts.from_json(json)
# print the JSON string representation of the object
print(Counts.to_json())

# convert the object into a dict
counts_dict = counts_instance.to_dict()
# create an instance of Counts from a dict
counts_from_dict = Counts.from_dict(counts_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


