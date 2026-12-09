# NylasAgentAccount1Settings

The settings required for a Nylas Agent Account.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**email** | **str** | The Agent Account&#39;s email address. The email&#39;s domain must match a domain you&#39;ve already [registered with Nylas](/docs/reference/api/manage-domains/). | 
**app_password** | **str** | Optional password that unlocks IMAP and SMTP-submission access to the Agent Account. Omit it and protocol-level access stays disabled. Must be 18–40 printable ASCII characters (codes 33–126) and contain at least one uppercase letter, one lowercase letter, and one digit. Stored as a bcrypt hash — it can&#39;t be retrieved later, only reset by updating the grant. See [Connect mail clients to an Agent Account](/docs/v3/agent-accounts/mail-clients/). | [optional] 

## Example

```python
from nylas_python_sdk.models.nylas_agent_account1_settings import NylasAgentAccount1Settings

# TODO update the JSON string below
json = "{}"
# create an instance of NylasAgentAccount1Settings from a JSON string
nylas_agent_account1_settings_instance = NylasAgentAccount1Settings.from_json(json)
# print the JSON string representation of the object
print(NylasAgentAccount1Settings.to_json())

# convert the object into a dict
nylas_agent_account1_settings_dict = nylas_agent_account1_settings_instance.to_dict()
# create an instance of NylasAgentAccount1Settings from a dict
nylas_agent_account1_settings_from_dict = NylasAgentAccount1Settings.from_dict(nylas_agent_account1_settings_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


