# SendBreakdownRowsInner


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**key** | **str** | The sending domain, sender email address, or recipient domain. &#x60;(others)&#x60; for the combined row. | [optional] 
**sent** | **int** | The number of messages Nylas accepted for delivery. | [optional] 
**delivered** | **int** | The number of messages the recipient&#39;s mail server accepted. | [optional] 
**bounced_hard** | **int** | The number of permanent bounces. | [optional] 
**complaints** | **int** | The number of recipients who marked the message as spam. | [optional] 
**complaint_eligible** | **int** | The number of messages the complaint rate divides by: messages delivered to mailbox providers that report spam complaints back to senders. Included in every row, except when &#x60;group_by&#x60; is &#x60;recipient_domain&#x60;. | [optional] 
**delivery_rate** | **float** | Delivered messages as a percentage of sent messages. | [optional] 
**bounce_rate** | **float** | Hard bounces as a percentage of sent messages. | [optional] 
**complaint_rate** | **float** | Complaints as a percentage of complaint-eligible messages. When &#x60;group_by&#x60; is &#x60;recipient_domain&#x60;, complaints as a percentage of delivered messages, and &#x60;null&#x60; for a domain with no complaints whose provider doesn&#39;t report them. | [optional] 
**is_others** | **bool** | &#x60;true&#x60; for the final row that combines every group past &#x60;limit&#x60;. | [optional] 

## Example

```python
from nylas_python_sdk.models.send_breakdown_rows_inner import SendBreakdownRowsInner

# TODO update the JSON string below
json = "{}"
# create an instance of SendBreakdownRowsInner from a JSON string
send_breakdown_rows_inner_instance = SendBreakdownRowsInner.from_json(json)
# print the JSON string representation of the object
print(SendBreakdownRowsInner.to_json())

# convert the object into a dict
send_breakdown_rows_inner_dict = send_breakdown_rows_inner_instance.to_dict()
# create an instance of SendBreakdownRowsInner from a dict
send_breakdown_rows_inner_from_dict = SendBreakdownRowsInner.from_dict(send_breakdown_rows_inner_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


