# SendTransactionalEmailRequestBccInner


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**email** | **str** | The recipient&#39;s email address. | [optional] 
**name** | **str** | The recipient&#39;s name. | [optional] 

## Example

```python
from nylas_python_sdk.models.send_transactional_email_request_bcc_inner import SendTransactionalEmailRequestBccInner

# TODO update the JSON string below
json = "{}"
# create an instance of SendTransactionalEmailRequestBccInner from a JSON string
send_transactional_email_request_bcc_inner_instance = SendTransactionalEmailRequestBccInner.from_json(json)
# print the JSON string representation of the object
print(SendTransactionalEmailRequestBccInner.to_json())

# convert the object into a dict
send_transactional_email_request_bcc_inner_dict = send_transactional_email_request_bcc_inner_instance.to_dict()
# create an instance of SendTransactionalEmailRequestBccInner from a dict
send_transactional_email_request_bcc_inner_from_dict = SendTransactionalEmailRequestBccInner.from_dict(send_transactional_email_request_bcc_inner_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


