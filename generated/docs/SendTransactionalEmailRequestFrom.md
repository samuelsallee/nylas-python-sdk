# SendTransactionalEmailRequestFrom

Information about the person sending the message.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**email** | **str** | The sender&#39;s email address. Must belong to an email domain that&#39;s been verified with Nylas. | [optional] 
**name** | **str** | The sender&#39;s name. | [optional] 

## Example

```python
from nylas_python_sdk.models.send_transactional_email_request_from import SendTransactionalEmailRequestFrom

# TODO update the JSON string below
json = "{}"
# create an instance of SendTransactionalEmailRequestFrom from a JSON string
send_transactional_email_request_from_instance = SendTransactionalEmailRequestFrom.from_json(json)
# print the JSON string representation of the object
print(SendTransactionalEmailRequestFrom.to_json())

# convert the object into a dict
send_transactional_email_request_from_dict = send_transactional_email_request_from_instance.to_dict()
# create an instance of SendTransactionalEmailRequestFrom from a dict
send_transactional_email_request_from_from_dict = SendTransactionalEmailRequestFrom.from_dict(send_transactional_email_request_from_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


