# CredentialOverride

Override the connector's client credentials with a stored credential record.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**provider** | **str** | The user&#39;s OAuth provider. | 
**settings** | [**CredentialOverrideSettings**](CredentialOverrideSettings.md) |  | 

## Example

```python
from nylas_python_sdk.models.credential_override import CredentialOverride

# TODO update the JSON string below
json = "{}"
# create an instance of CredentialOverride from a JSON string
credential_override_instance = CredentialOverride.from_json(json)
# print the JSON string representation of the object
print(CredentialOverride.to_json())

# convert the object into a dict
credential_override_dict = credential_override_instance.to_dict()
# create an instance of CredentialOverride from a dict
credential_override_from_dict = CredentialOverride.from_dict(credential_override_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


