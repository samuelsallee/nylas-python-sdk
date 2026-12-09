# TrackingMessageOpens

Opens of the message. Opens are counted per message, not per recipient.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**total** | **int** | The number of opens, including repeat opens. | [optional] 
**first_at** | **int** | When the message was first opened, as a Unix timestamp in seconds. &#x60;null&#x60; if it hasn&#39;t been opened. | [optional] 
**last_at** | **int** | When the message was last opened, as a Unix timestamp in seconds. &#x60;null&#x60; if it hasn&#39;t been opened. | [optional] 

## Example

```python
from nylas_python_sdk.models.tracking_message_opens import TrackingMessageOpens

# TODO update the JSON string below
json = "{}"
# create an instance of TrackingMessageOpens from a JSON string
tracking_message_opens_instance = TrackingMessageOpens.from_json(json)
# print the JSON string representation of the object
print(TrackingMessageOpens.to_json())

# convert the object into a dict
tracking_message_opens_dict = tracking_message_opens_instance.to_dict()
# create an instance of TrackingMessageOpens from a dict
tracking_message_opens_from_dict = TrackingMessageOpens.from_dict(tracking_message_opens_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


