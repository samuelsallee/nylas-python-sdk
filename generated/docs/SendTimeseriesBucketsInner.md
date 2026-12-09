# SendTimeseriesBucketsInner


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
**start** | **date** | The first day in the bucket. | [optional] 
**end** | **date** | The last day in the bucket. | [optional] 
**bounce_rate** | **float** | Hard bounces as a percentage of sent messages. &#x60;null&#x60; when no messages were sent. | [optional] 
**complaint_rate** | **float** | Complaints as a percentage of complaint-eligible messages. &#x60;null&#x60; when the bucket has no complaint-eligible messages. | [optional] 

## Example

```python
from nylas_python_sdk.models.send_timeseries_buckets_inner import SendTimeseriesBucketsInner

# TODO update the JSON string below
json = "{}"
# create an instance of SendTimeseriesBucketsInner from a JSON string
send_timeseries_buckets_inner_instance = SendTimeseriesBucketsInner.from_json(json)
# print the JSON string representation of the object
print(SendTimeseriesBucketsInner.to_json())

# convert the object into a dict
send_timeseries_buckets_inner_dict = send_timeseries_buckets_inner_instance.to_dict()
# create an instance of SendTimeseriesBucketsInner from a dict
send_timeseries_buckets_inner_from_dict = SendTimeseriesBucketsInner.from_dict(send_timeseries_buckets_inner_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


