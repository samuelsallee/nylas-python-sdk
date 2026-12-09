# SendMessageRequestToInner


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**name** | **str** | The name of the person the message will be sent to. | [optional] 
**email** | **str** | The email address of the person the message will be sent to. | [optional] 

## Example

```python
from nylas_python_sdk.models.send_message_request_to_inner import SendMessageRequestToInner

# TODO update the JSON string below
json = "{}"
# create an instance of SendMessageRequestToInner from a JSON string
send_message_request_to_inner_instance = SendMessageRequestToInner.from_json(json)
# print the JSON string representation of the object
print(SendMessageRequestToInner.to_json())

# convert the object into a dict
send_message_request_to_inner_dict = send_message_request_to_inner_instance.to_dict()
# create an instance of SendMessageRequestToInner from a dict
send_message_request_to_inner_from_dict = SendMessageRequestToInner.from_dict(send_message_request_to_inner_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


