# PatchCredentialByIdRequest


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**name** | **str** | The credential name. | [optional] 
**credential_data** | **str** | An object that specifies some special information required for the credential. This information is securely encoded and stored, and is _not_ visible to users.  For the [Google App Permission flow](/docs/v3/auth/bulk-auth-grants/#create-google-bulk-authentication-grants), this field must contain the &#x60;private_key_id&#x60;, &#x60;private_key&#x60;, and &#x60;client_email&#x60;.  For the [Microsoft App Permission flow](/docs/v3/auth/bulk-auth-grants/#create-microsoft-bulk-authentication-grants), this field must contain the Azure &#x60;client_id&#x60; and &#x60;client_secret&#x60;.  To use the credential to override a connector, this field must contain the &#x60;client_id&#x60; and &#x60;client_secret&#x60;. | [optional] 

## Example

```python
from nylas_python_sdk.models.patch_credential_by_id_request import PatchCredentialByIdRequest

# TODO update the JSON string below
json = "{}"
# create an instance of PatchCredentialByIdRequest from a JSON string
patch_credential_by_id_request_instance = PatchCredentialByIdRequest.from_json(json)
# print the JSON string representation of the object
print(PatchCredentialByIdRequest.to_json())

# convert the object into a dict
patch_credential_by_id_request_dict = patch_credential_by_id_request_instance.to_dict()
# create an instance of PatchCredentialByIdRequest from a dict
patch_credential_by_id_request_from_dict = PatchCredentialByIdRequest.from_dict(patch_credential_by_id_request_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


