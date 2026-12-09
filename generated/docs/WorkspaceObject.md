# WorkspaceObject


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**application_id** | **str** | The ID of the application the workspace is associated with. | [optional] 
**auto_group** | **bool** | When &#x60;true&#x60;, specifies that newly created grants in the application are automatically assigned to the workspace if their email address&#39; domain matches the &#x60;domain&#x60;. | [optional] 
**created_at** | **int** | When the workspace was created, in seconds using the Unix timestamp format. | [optional] 
**default** | **bool** | When &#x60;true&#x60;, the workspace is the application&#39;s default workspace, which Nylas creates and manages. Nylas includes this field only in responses to &#x60;GET&#x60; requests. For more information, see the [Workspaces overview](/docs/reference/api/workspaces/). | [optional] 
**domain** | **str** | The email domain associated with the workspace. Nylas omits this field if the workspace was created without a domain. | [optional] 
**name** | **str** | The name of the workspace. | [optional] 
**policy_id** | **str** | The ID of the [policy](/docs/v3/agent-accounts/policies-rules-lists/) attached to the workspace. The policy applies to Agent Accounts in the workspace. Nylas omits this field if the workspace has no policy. | [optional] 
**rule_ids** | **List[str]** | The IDs of any [rules](/docs/v3/agent-accounts/policies-rules-lists/#rules) attached to the workspace. The rules apply to Agent Accounts in the workspace. Nylas omits this field if the workspace has no rules. | [optional] 
**updated_at** | **int** | When the workspace was last updated, in seconds using the Unix timestamp format. Initially, this value is the same as &#x60;created_at&#x60;. | [optional] 
**workspace_id** | **str** | The workspace ID. | [optional] 

## Example

```python
from nylas_python_sdk.models.workspace_object import WorkspaceObject

# TODO update the JSON string below
json = "{}"
# create an instance of WorkspaceObject from a JSON string
workspace_object_instance = WorkspaceObject.from_json(json)
# print the JSON string representation of the object
print(WorkspaceObject.to_json())

# convert the object into a dict
workspace_object_dict = workspace_object_instance.to_dict()
# create an instance of WorkspaceObject from a dict
workspace_object_from_dict = WorkspaceObject.from_dict(workspace_object_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


