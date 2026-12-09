# GrantObject


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**account_id** | **str** | The v2 Nylas account ID. This field appears only if the grant was created by migrating a v2 connected account. | [optional] 
**blocked** | **bool** | When &#x60;true&#x60;, indicates that the grant is blocked from accessing the Nylas APIs. | [optional] 
**created_at** | **int** | When the grant was created, in seconds using the Unix timestamp format. | 
**email** | **str** | The email address associated with the grant. If the provider supports &#x60;id_token&#x60; and exposes the user&#39;s email address, Nylas automatically extracts this value. | [optional] 
**grant_status** | **str** | Specifies whether the grant is valid or the user needs to re-authenticate. | [optional] 
**id** | **str** | A unique identifier for the grant. | 
**ip** | **str** | The user&#39;s client IP address. Mostly useful for [Hosted OAuth](/docs/v3/auth/hosted-oauth-apikey/). | [optional] 
**name** | **str** | The user&#39;s display name. | [optional] 
**provider** | **str** | The provider that the user authenticated with. | 
**provider_user_id** | **str** | The user&#39;s provider ID. This field might be changed at any time by the provider. | [optional] 
**scope** | **List[str]** | An array of [granular scopes](/docs/dev-guide/scopes/) associated with the grant. If none are specified, Nylas uses the default scopes from the [connector](/docs/reference/api/connectors-integrations/). Nylas omits this field for grants that have no scopes, such as Agent Account and virtual calendar grants. | [optional] 
**settings** | **str** | A list of settings associated with the grant. The contents of this object might differ between grants or depending on the provider. | [optional] 
**email_aliases** | **List[str]** | An array of found email aliases for this grant. Only returned if special query parameter &#x60;expose_aliases&#x60; for  [Get Grant](/docs/reference/api/manage-grants/get_grant_by_id/) is used and set to &#x60;true&#x60;. Applicable only for Google and Microsoft grants. For Microsoft, aliases require a Microsoft 365 / Exchange Online mailbox. Free Outlook.com (consumer) accounts have no aliases to expose, so this field is omitted from the response even when &#x60;expose_aliases&#x3D;true&#x60;. | [optional] 
**state** | **str** | The initial state that was set as part of the authentication process. Nylas passes this value back to your project without modifying it. You can use this field for verification, or to track information about the user. | [optional] 
**updated_at** | **int** | When the user last authenticated their grant, in seconds using the Unix timestamp format. Initially, this value is the same as &#x60;created_at&#x60;. | [optional] 
**user_agent** | **str** | The user&#39;s [client or browser information](https://www.useragents.me/). Mostly useful for [Hosted OAuth](/docs/v3/auth/hosted-oauth-apikey/). | [optional] 
**workspace_id** | **str** | The ID of the [workspace](/docs/dev-guide/platform/workspaces/) the grant belongs to, if any. Nylas always returns this field for Agent Accounts. For grants from other providers, Nylas omits it when the grant is in the application&#39;s default workspace and returns it when the grant is in any other workspace. | [optional] 
**credential_id** | **str** | The ID of the Credential the grant is associated with. Grant will use this Credential for provider communication. | [optional] 

## Example

```python
from nylas_python_sdk.models.grant_object import GrantObject

# TODO update the JSON string below
json = "{}"
# create an instance of GrantObject from a JSON string
grant_object_instance = GrantObject.from_json(json)
# print the JSON string representation of the object
print(GrantObject.to_json())

# convert the object into a dict
grant_object_dict = grant_object_instance.to_dict()
# create an instance of GrantObject from a dict
grant_object_from_dict = GrantObject.from_dict(grant_object_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


