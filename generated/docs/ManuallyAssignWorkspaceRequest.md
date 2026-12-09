# ManuallyAssignWorkspaceRequest


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**assign_grants** | **List[str]** | A list of grant IDs to be assigned to the workspace. | [optional] 
**remove_grants** | **List[str]** | A list of grant IDs to remove from the workspace. Nylas clears each grant&#39;s &#x60;workspace_id&#x60;. The grant isn&#39;t moved to the application&#39;s default workspace. | [optional] 

## Example

```python
from nylas_python_sdk.models.manually_assign_workspace_request import ManuallyAssignWorkspaceRequest

# TODO update the JSON string below
json = "{}"
# create an instance of ManuallyAssignWorkspaceRequest from a JSON string
manually_assign_workspace_request_instance = ManuallyAssignWorkspaceRequest.from_json(json)
# print the JSON string representation of the object
print(ManuallyAssignWorkspaceRequest.to_json())

# convert the object into a dict
manually_assign_workspace_request_dict = manually_assign_workspace_request_instance.to_dict()
# create an instance of ManuallyAssignWorkspaceRequest from a dict
manually_assign_workspace_request_from_dict = ManuallyAssignWorkspaceRequest.from_dict(manually_assign_workspace_request_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


