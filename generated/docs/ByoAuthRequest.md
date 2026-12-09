# ByoAuthRequest


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**provider** | **str** | The account&#39;s provider. Use &#x60;nylas&#x60; to create an Agent Account. | 
**settings** | [**NylasAgentAccount1Settings**](NylasAgentAccount1Settings.md) |  | 
**scope** | **List[str]** | A list of scopes for the grant. | [optional] 
**state** | **str** | An optional state value that Nylas returns to your project when the authentication flow completes. If you include the &#x60;state&#x60;, Nylas returns the unmodified value to your project. You can use this for verification, or to track information about the account.  For more information about the &#x60;state&#x60; parameter, see the [OAuth 2.0 specification](https://datatracker.ietf.org/doc/html/rfc6749) or the [official OAuth 2.0 documentation](https://www.oauth.com/oauth2-servers/authorization/the-authorization-request/). | [optional] 
**name** | **str** | The Agent Account&#39;s display name. Nylas stores this as the grant&#39;s &#x60;name&#x60; and uses it as the default &#x60;From&#x60; display name when the account sends email, so a recipient sees &#x60;Sales Agent &lt;sales-agent@agents.yourcompany.com&gt;&#x60; instead of the bare address. Omit it and the account sends with no display name. You can override the name on an individual message with the &#x60;from&#x60; field on [send](/docs/reference/api/messages/send-message/). | [optional] 
**workspace_id** | **str** | The ID of the [workspace](/docs/reference/api/workspaces/) to place the Agent Account in. The workspace&#39;s &#x60;policy_id&#x60; and &#x60;rule_ids&#x60; govern the account&#39;s limits, spam detection, and mail rules. If omitted, Nylas auto-groups the account into a workspace whose &#x60;domain&#x60; matches the email address (when &#x60;auto_group&#x60; is enabled), or places it in the application&#39;s default workspace. | [optional] 

## Example

```python
from nylas_python_sdk.models.byo_auth_request import ByoAuthRequest

# TODO update the JSON string below
json = "{}"
# create an instance of ByoAuthRequest from a JSON string
byo_auth_request_instance = ByoAuthRequest.from_json(json)
# print the JSON string representation of the object
print(ByoAuthRequest.to_json())

# convert the object into a dict
byo_auth_request_dict = byo_auth_request_instance.to_dict()
# create an instance of ByoAuthRequest from a dict
byo_auth_request_from_dict = ByoAuthRequest.from_dict(byo_auth_request_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


