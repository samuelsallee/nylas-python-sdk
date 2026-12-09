# UpdateWorkspaceRequest


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**auto_group** | **bool** | When &#x60;true&#x60;, specifies that newly created grants in the application are automatically assigned to the workspace if their email address&#39; domain matches the &#x60;domain&#x60;. Nylas returns a 400 error if you set this to &#x60;true&#x60; on a workspace without a &#x60;domain&#x60;. | [optional] 
**name** | **str** | A short, descriptive name for the workspace. | [optional] 
**policy_id** | **str** | The ID of the [policy](/docs/v3/agent-accounts/policies-rules-lists/) to attach to the workspace. Set a policy ID to attach the policy, set &#x60;null&#x60; to detach the current policy, or omit the field to keep the current value. The policy must belong to your application. | [optional] 
**rule_ids** | **List[str]** | The IDs of any [rules](/docs/v3/agent-accounts/policies-rules-lists/#rules) to attach to the workspace. Set an array to replace the current rules, set &#x60;null&#x60; or an empty array to detach all rules, or omit the field to keep the current value. Each rule must belong to your application. | [optional] 

## Example

```python
from nylas_python_sdk.models.update_workspace_request import UpdateWorkspaceRequest

# TODO update the JSON string below
json = "{}"
# create an instance of UpdateWorkspaceRequest from a JSON string
update_workspace_request_instance = UpdateWorkspaceRequest.from_json(json)
# print the JSON string representation of the object
print(UpdateWorkspaceRequest.to_json())

# convert the object into a dict
update_workspace_request_dict = update_workspace_request_instance.to_dict()
# create an instance of UpdateWorkspaceRequest from a dict
update_workspace_request_from_dict = UpdateWorkspaceRequest.from_dict(update_workspace_request_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


