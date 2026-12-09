# SendMessageRequestBccInner


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**name** | **str** | The name of the person BCC&#39;d on the message. | [optional] 
**email** | **str** | The email address of the person BCC&#39;d on the message. | [optional] 

## Example

```python
from nylas_python_sdk.models.send_message_request_bcc_inner import SendMessageRequestBccInner

# TODO update the JSON string below
json = "{}"
# create an instance of SendMessageRequestBccInner from a JSON string
send_message_request_bcc_inner_instance = SendMessageRequestBccInner.from_json(json)
# print the JSON string representation of the object
print(SendMessageRequestBccInner.to_json())

# convert the object into a dict
send_message_request_bcc_inner_dict = send_message_request_bcc_inner_instance.to_dict()
# create an instance of SendMessageRequestBccInner from a dict
send_message_request_bcc_inner_from_dict = SendMessageRequestBccInner.from_dict(send_message_request_bcc_inner_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


