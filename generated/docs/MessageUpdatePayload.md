# MessageUpdatePayload


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**starred** | **bool** | Set to &#x60;true&#x60; to mark as starred; &#x60;false&#x60; to mark as not starred. | [optional] 
**unread** | **bool** | Set to &#x60;true&#x60; to mark as unread; &#x60;false&#x60; to mark as read. | [optional] 
**folders** | **List[str]** | The ID(s) of the folder(s) to apply, overwriting all folders previously associated with the message. Microsoft messages can be in a single folder only. Google allows a single message to appear in multiple folders. | [optional] 
**metadata** | **Dict[str, str]** | The metadata associated with the object. For more information, see [Metadata](/docs/reference/api/#metadata). | [optional] 

## Example

```python
from nylas_python_sdk.models.message_update_payload import MessageUpdatePayload

# TODO update the JSON string below
json = "{}"
# create an instance of MessageUpdatePayload from a JSON string
message_update_payload_instance = MessageUpdatePayload.from_json(json)
# print the JSON string representation of the object
print(MessageUpdatePayload.to_json())

# convert the object into a dict
message_update_payload_dict = message_update_payload_instance.to_dict()
# create an instance of MessageUpdatePayload from a dict
message_update_payload_from_dict = MessageUpdatePayload.from_dict(message_update_payload_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


