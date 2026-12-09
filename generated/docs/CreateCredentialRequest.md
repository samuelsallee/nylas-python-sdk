# CreateCredentialRequest


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**name** | **str** | The name of the credential. Must be unique. | 
**credential_type** | **str** | The type of the credential. For the [Microsoft Admin Consent flow](/docs/v3/auth/bulk-auth-grants/#create-microsoft-bulk-authentication-grants), the type must be &#x60;adminconsent&#x60;. | 
**credential_data** | **str** | An object that specifies some special information required for the credential. This information is securely encoded and stored, and isn&#39;t visible to users.  For the Microsoft Admin Consent 2.0 flow, this field must contain the &#x60;tenant&#x60; (either yours or the user&#39;s). If you don&#39;t specify the Azure &#x60;client_id&#x60; and &#x60;client_secret&#x60; Nylas uses the information from your Nylas application&#39;s Microsoft connector. | 

## Example

```python
from nylas_python_sdk.models.create_credential_request import CreateCredentialRequest

# TODO update the JSON string below
json = "{}"
# create an instance of CreateCredentialRequest from a JSON string
create_credential_request_instance = CreateCredentialRequest.from_json(json)
# print the JSON string representation of the object
print(CreateCredentialRequest.to_json())

# convert the object into a dict
create_credential_request_dict = create_credential_request_instance.to_dict()
# create an instance of CreateCredentialRequest from a dict
create_credential_request_from_dict = CreateCredentialRequest.from_dict(create_credential_request_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


