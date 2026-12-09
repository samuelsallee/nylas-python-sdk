# SendMessageRequestCustomHeadersInner


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**name** | **str** | The header name. | [optional] 
**value** | **str** | The header value. | [optional] 

## Example

```python
from nylas_python_sdk.models.send_message_request_custom_headers_inner import SendMessageRequestCustomHeadersInner

# TODO update the JSON string below
json = "{}"
# create an instance of SendMessageRequestCustomHeadersInner from a JSON string
send_message_request_custom_headers_inner_instance = SendMessageRequestCustomHeadersInner.from_json(json)
# print the JSON string representation of the object
print(SendMessageRequestCustomHeadersInner.to_json())

# convert the object into a dict
send_message_request_custom_headers_inner_dict = send_message_request_custom_headers_inner_instance.to_dict()
# create an instance of SendMessageRequestCustomHeadersInner from a dict
send_message_request_custom_headers_inner_from_dict = SendMessageRequestCustomHeadersInner.from_dict(send_message_request_custom_headers_inner_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


