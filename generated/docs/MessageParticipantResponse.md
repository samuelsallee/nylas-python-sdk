# MessageParticipantResponse

A name/email address pair.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**name** | **str** |  | [optional] 
**email** | **str** |  | [optional] 

## Example

```python
from nylas_python_sdk.models.message_participant_response import MessageParticipantResponse

# TODO update the JSON string below
json = "{}"
# create an instance of MessageParticipantResponse from a JSON string
message_participant_response_instance = MessageParticipantResponse.from_json(json)
# print the JSON string representation of the object
print(MessageParticipantResponse.to_json())

# convert the object into a dict
message_participant_response_dict = message_participant_response_instance.to_dict()
# create an instance of MessageParticipantResponse from a dict
message_participant_response_from_dict = MessageParticipantResponse.from_dict(message_participant_response_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


