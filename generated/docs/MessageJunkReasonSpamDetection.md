# MessageJunkReasonSpamDetection

The spam detection result for the message.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**is_spam** | **bool** | If &#x60;true&#x60;, the message&#39;s score met or exceeded the spam threshold. | [optional] 
**score** | **float** | The total spam score of the message. | [optional] 
**threshold** | **float** | The score at which a message is classified as spam. | [optional] 
**symbols** | [**List[MessageJunkReasonSpamDetectionSymbolsInner]**](MessageJunkReasonSpamDetectionSymbolsInner.md) | The spam indicators that the message triggered. | [optional] 

## Example

```python
from nylas_python_sdk.models.message_junk_reason_spam_detection import MessageJunkReasonSpamDetection

# TODO update the JSON string below
json = "{}"
# create an instance of MessageJunkReasonSpamDetection from a JSON string
message_junk_reason_spam_detection_instance = MessageJunkReasonSpamDetection.from_json(json)
# print the JSON string representation of the object
print(MessageJunkReasonSpamDetection.to_json())

# convert the object into a dict
message_junk_reason_spam_detection_dict = message_junk_reason_spam_detection_instance.to_dict()
# create an instance of MessageJunkReasonSpamDetection from a dict
message_junk_reason_spam_detection_from_dict = MessageJunkReasonSpamDetection.from_dict(message_junk_reason_spam_detection_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


