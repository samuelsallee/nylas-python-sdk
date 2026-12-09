# ServiceAccount

Service account credential for Google App Permission.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**name** | **str** | The name of the credential. Must be unique. | 
**credential_type** | **str** | The type of the credential. For the App Permission flow (currently supported for [Google App Permission](/docs/v3/auth/bulk-auth-grants/#create-google-bulk-authentication-grants) only), the type must be &#x60;serviceaccount&#x60;. | 
**credential_data** | **str** | An object that specifies some special information required for the credential. This information is securely encoded and stored, and is _not_ visible to end users. &lt;/br&gt;&lt;/br&gt; For the [Google App Permission flow](/docs/v3/auth/bulk-auth-grants/#create-google-bulk-authentication-grants), this field must contain the &#x60;private_key_id&#x60;, &#x60;private_key&#x60;, and &#x60;client_email&#x60;. | 

## Example

```python
from nylas_python_sdk.models.service_account import ServiceAccount

# TODO update the JSON string below
json = "{}"
# create an instance of ServiceAccount from a JSON string
service_account_instance = ServiceAccount.from_json(json)
# print the JSON string representation of the object
print(ServiceAccount.to_json())

# convert the object into a dict
service_account_dict = service_account_instance.to_dict()
# create an instance of ServiceAccount from a dict
service_account_from_dict = ServiceAccount.from_dict(service_account_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


