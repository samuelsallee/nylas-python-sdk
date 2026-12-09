# TransactionalSendMessageTrackingOptions

Tracking options for the message.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**opens** | **bool** | When &#x60;true&#x60;, shows that message open tracking is enabled. | [optional] 
**links** | **bool** | When &#x60;true&#x60;, shows that link clicked tracking is enabled. | [optional] 
**label** | **str** | A label describing the message tracking purpose. | [optional] 

## Example

```python
from nylas_python_sdk.models.transactional_send_message_tracking_options import TransactionalSendMessageTrackingOptions

# TODO update the JSON string below
json = "{}"
# create an instance of TransactionalSendMessageTrackingOptions from a JSON string
transactional_send_message_tracking_options_instance = TransactionalSendMessageTrackingOptions.from_json(json)
# print the JSON string representation of the object
print(TransactionalSendMessageTrackingOptions.to_json())

# convert the object into a dict
transactional_send_message_tracking_options_dict = transactional_send_message_tracking_options_instance.to_dict()
# create an instance of TransactionalSendMessageTrackingOptions from a dict
transactional_send_message_tracking_options_from_dict = TransactionalSendMessageTrackingOptions.from_dict(transactional_send_message_tracking_options_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


