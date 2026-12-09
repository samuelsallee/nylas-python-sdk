# DeleteCredentialById200Response


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**request_id** | **str** | The request ID. | [optional] 

## Example

```python
from nylas_python_sdk.models.delete_credential_by_id200_response import DeleteCredentialById200Response

# TODO update the JSON string below
json = "{}"
# create an instance of DeleteCredentialById200Response from a JSON string
delete_credential_by_id200_response_instance = DeleteCredentialById200Response.from_json(json)
# print the JSON string representation of the object
print(DeleteCredentialById200Response.to_json())

# convert the object into a dict
delete_credential_by_id200_response_dict = delete_credential_by_id200_response_instance.to_dict()
# create an instance of DeleteCredentialById200Response from a dict
delete_credential_by_id200_response_from_dict = DeleteCredentialById200Response.from_dict(delete_credential_by_id200_response_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


