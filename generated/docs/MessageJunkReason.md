# MessageJunkReason

(Agent Accounts only) The reason the message was moved to the Junk folder. Nylas returns this field for messages in the Junk folder when you set the `fields` query parameter to `include_junk_reason`.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**source** | **str** | What moved the message to Junk: &#x60;rule&#x60; for a rule match, or &#x60;spamd&#x60; for spam detection. | [optional] 
**matched_rule_ids** | **List[str]** | The IDs of the rules that matched the message. | [optional] 
**spam_detection** | [**MessageJunkReasonSpamDetection**](MessageJunkReasonSpamDetection.md) |  | [optional] 

## Example

```python
from nylas_python_sdk.models.message_junk_reason import MessageJunkReason

# TODO update the JSON string below
json = "{}"
# create an instance of MessageJunkReason from a JSON string
message_junk_reason_instance = MessageJunkReason.from_json(json)
# print the JSON string representation of the object
print(MessageJunkReason.to_json())

# convert the object into a dict
message_junk_reason_dict = message_junk_reason_instance.to_dict()
# create an instance of MessageJunkReason from a dict
message_junk_reason_from_dict = MessageJunkReason.from_dict(message_junk_reason_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


