# MessageJunkReasonSpamDetectionSymbolsInner


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**name** | **str** | The name of the spam indicator. | [optional] 
**score** | **float** | The amount this indicator added to the spam score. | [optional] 
**description** | **str** | A description of the spam indicator. | [optional] 

## Example

```python
from nylas_python_sdk.models.message_junk_reason_spam_detection_symbols_inner import MessageJunkReasonSpamDetectionSymbolsInner

# TODO update the JSON string below
json = "{}"
# create an instance of MessageJunkReasonSpamDetectionSymbolsInner from a JSON string
message_junk_reason_spam_detection_symbols_inner_instance = MessageJunkReasonSpamDetectionSymbolsInner.from_json(json)
# print the JSON string representation of the object
print(MessageJunkReasonSpamDetectionSymbolsInner.to_json())

# convert the object into a dict
message_junk_reason_spam_detection_symbols_inner_dict = message_junk_reason_spam_detection_symbols_inner_instance.to_dict()
# create an instance of MessageJunkReasonSpamDetectionSymbolsInner from a dict
message_junk_reason_spam_detection_symbols_inner_from_dict = MessageJunkReasonSpamDetectionSymbolsInner.from_dict(message_junk_reason_spam_detection_symbols_inner_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


