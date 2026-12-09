# GetMessageSendEvents200Response


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**request_id** | **str** | The request ID. | [optional] 
**data** | [**SendMessage**](SendMessage.md) |  | [optional] 

## Example

```python
from nylas_python_sdk.models.get_message_send_events200_response import GetMessageSendEvents200Response

# TODO update the JSON string below
json = "{}"
# create an instance of GetMessageSendEvents200Response from a JSON string
get_message_send_events200_response_instance = GetMessageSendEvents200Response.from_json(json)
# print the JSON string representation of the object
print(GetMessageSendEvents200Response.to_json())

# convert the object into a dict
get_message_send_events200_response_dict = get_message_send_events200_response_instance.to_dict()
# create an instance of GetMessageSendEvents200Response from a dict
get_message_send_events200_response_from_dict = GetMessageSendEvents200Response.from_dict(get_message_send_events200_response_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


