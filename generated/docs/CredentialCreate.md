# CredentialCreate


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**name** | **str** | A name for the API key, such as the service that uses it. Nylas trims leading and trailing spaces. | 
**status** | **str** | Whether the API key can authenticate. | [optional] [default to 'active']
**expires_at** | **int** | When the API key expires, as a Unix timestamp in seconds. It must be in the future and no more than 10 years ahead. You can&#39;t change it later, so create a new API key to use a different expiration. | 

## Example

```python
from nylas_python_sdk.models.credential_create import CredentialCreate

# TODO update the JSON string below
json = "{}"
# create an instance of CredentialCreate from a JSON string
credential_create_instance = CredentialCreate.from_json(json)
# print the JSON string representation of the object
print(CredentialCreate.to_json())

# convert the object into a dict
credential_create_dict = credential_create_instance.to_dict()
# create an instance of CredentialCreate from a dict
credential_create_from_dict = CredentialCreate.from_dict(credential_create_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


