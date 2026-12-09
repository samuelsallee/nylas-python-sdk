# SendMessageRequestFromInner


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**name** | **str** | The name of the user sending the message. | [optional] 
**email** | **str** | The email address of the user sending the message. | 

## Example

```python
from nylas_python_sdk.models.send_message_request_from_inner import SendMessageRequestFromInner

# TODO update the JSON string below
json = "{}"
# create an instance of SendMessageRequestFromInner from a JSON string
send_message_request_from_inner_instance = SendMessageRequestFromInner.from_json(json)
# print the JSON string representation of the object
print(SendMessageRequestFromInner.to_json())

# convert the object into a dict
send_message_request_from_inner_dict = send_message_request_from_inner_instance.to_dict()
# create an instance of SendMessageRequestFromInner from a dict
send_message_request_from_inner_from_dict = SendMessageRequestFromInner.from_dict(send_message_request_from_inner_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


