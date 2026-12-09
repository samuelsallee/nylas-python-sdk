# SendTransactionalEmail200Response


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**data** | [**TransactionalSendMessage**](TransactionalSendMessage.md) |  | [optional] 
**request_id** | **str** | The request ID. | [optional] 

## Example

```python
from nylas_python_sdk.models.send_transactional_email200_response import SendTransactionalEmail200Response

# TODO update the JSON string below
json = "{}"
# create an instance of SendTransactionalEmail200Response from a JSON string
send_transactional_email200_response_instance = SendTransactionalEmail200Response.from_json(json)
# print the JSON string representation of the object
print(SendTransactionalEmail200Response.to_json())

# convert the object into a dict
send_transactional_email200_response_dict = send_transactional_email200_response_instance.to_dict()
# create an instance of SendTransactionalEmail200Response from a dict
send_transactional_email200_response_from_dict = SendTransactionalEmail200Response.from_dict(send_transactional_email200_response_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


