# SendMessageRequestCcInner


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**name** | **str** | The name of the person CC&#39;d on the message. | [optional] 
**email** | **str** | The email address of the person CC&#39;d on the message. | [optional] 

## Example

```python
from nylas_python_sdk.models.send_message_request_cc_inner import SendMessageRequestCcInner

# TODO update the JSON string below
json = "{}"
# create an instance of SendMessageRequestCcInner from a JSON string
send_message_request_cc_inner_instance = SendMessageRequestCcInner.from_json(json)
# print the JSON string representation of the object
print(SendMessageRequestCcInner.to_json())

# convert the object into a dict
send_message_request_cc_inner_dict = send_message_request_cc_inner_instance.to_dict()
# create an instance of SendMessageRequestCcInner from a dict
send_message_request_cc_inner_from_dict = SendMessageRequestCcInner.from_dict(send_message_request_cc_inner_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


