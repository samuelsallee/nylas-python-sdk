# PatchGrantByIdRequest


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**name** | **str** | The display name stored on the grant. An [Agent Account](/docs/v3/agent-accounts/) uses it as the &#x60;From&#x60; name on messages that don&#39;t set &#x60;from&#x60; and on calendar invitations. The next message uses the new name. An empty string isn&#39;t accepted. | [optional] 
**settings** | **str** | Provider-specific settings for the grant. For OAuth providers, this typically contains the &#x60;refresh_token&#x60;. Nylas does not deep merge a non-empty object with stored settings, so include all fields required by the provider for this update. An empty object is accepted as a no-op. | [optional] 
**scope** | **List[str]** | A list of OAuth scopes to validate for the grant update. When Nylas can read the authoritative scopes from the stored provider grant, it stores and returns those provider-granted scopes instead of the values in this array. This field cannot grant or revoke provider permissions. To change provider permissions, the user must re-authenticate through the provider&#39;s OAuth consent flow. | [optional] 
**workspace_id** | **str** | The ID of the [workspace](/docs/dev-guide/platform/workspaces/) to move the grant to. The workspace must belong to the same application as the grant. The workspace&#39;s domain doesn&#39;t need to match the grant&#39;s email domain. Omit the field to leave the grant&#39;s workspace unchanged. This field can&#39;t remove a grant from its workspace. Use &#x60;remove_grants&#x60; on the [Update workspace assignments](/docs/reference/api/workspaces/manually-assign-workspace/) endpoint instead. | [optional] 

## Example

```python
from nylas_python_sdk.models.patch_grant_by_id_request import PatchGrantByIdRequest

# TODO update the JSON string below
json = "{}"
# create an instance of PatchGrantByIdRequest from a JSON string
patch_grant_by_id_request_instance = PatchGrantByIdRequest.from_json(json)
# print the JSON string representation of the object
print(PatchGrantByIdRequest.to_json())

# convert the object into a dict
patch_grant_by_id_request_dict = patch_grant_by_id_request_instance.to_dict()
# create an instance of PatchGrantByIdRequest from a dict
patch_grant_by_id_request_from_dict = PatchGrantByIdRequest.from_dict(patch_grant_by_id_request_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


