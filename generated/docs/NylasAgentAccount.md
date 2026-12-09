# NylasAgentAccount

Connector for Nylas-hosted [Agent Account](/docs/v3/agent-accounts/) email and calendar mailboxes. Agent Account connectors don't support the `scope` field.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**provider** | **str** | The provider type (in this case, &#x60;nylas&#x60;). | 

## Example

```python
from nylas_python_sdk.models.nylas_agent_account import NylasAgentAccount

# TODO update the JSON string below
json = "{}"
# create an instance of NylasAgentAccount from a JSON string
nylas_agent_account_instance = NylasAgentAccount.from_json(json)
# print the JSON string representation of the object
print(NylasAgentAccount.to_json())

# convert the object into a dict
nylas_agent_account_dict = nylas_agent_account_instance.to_dict()
# create an instance of NylasAgentAccount from a dict
nylas_agent_account_from_dict = NylasAgentAccount.from_dict(nylas_agent_account_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


