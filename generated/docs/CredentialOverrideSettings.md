# CredentialOverrideSettings

A list of settings required by the provider, including the `refresh_token`.  If you add the `credential_id` field with the UUID of an existing [credential record](/docs/reference/api/connector-credentials/), Nylas uses the provider's `client_id` and `client_secret` from the credential record.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**refresh_token** | **str** | The refresh token associated with the email account. | [optional] 
**credential_id** | **str** | The UUID of an existing [credential record](/docs/reference/api/connector-credentials/) that Nylas can use to override the default connector settings. | [optional] 

## Example

```python
from nylas_python_sdk.models.credential_override_settings import CredentialOverrideSettings

# TODO update the JSON string below
json = "{}"
# create an instance of CredentialOverrideSettings from a JSON string
credential_override_settings_instance = CredentialOverrideSettings.from_json(json)
# print the JSON string representation of the object
print(CredentialOverrideSettings.to_json())

# convert the object into a dict
credential_override_settings_dict = credential_override_settings_instance.to_dict()
# create an instance of CredentialOverrideSettings from a dict
credential_override_settings_from_dict = CredentialOverrideSettings.from_dict(credential_override_settings_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


