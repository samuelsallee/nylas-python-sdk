# CreateWorkspaceRequest


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**auto_group** | **bool** | When &#x60;true&#x60;, specifies that newly created grants in the application are automatically assigned to the workspace if their email address&#39; domain matches the &#x60;domain&#x60;. If you omit this field, it defaults to &#x60;true&#x60; when you set a &#x60;domain&#x60; and to &#x60;false&#x60; when you don&#39;t. Automatic grouping needs a &#x60;domain&#x60;, so leave this field &#x60;false&#x60; on a workspace without one. | [optional] 
**domain** | **str** | The email domain associated with the workspace, such as &#x60;nylas.com&#x60;. Optional. Set it when you want Nylas to group grants by domain automatically. Each domain can belong to only one workspace per application, and Nylas returns a 400 error if the domain is already in use. Domain matching for automatic grouping is exact and case-sensitive, so subdomains don&#39;t match their parent domain. You can&#39;t add, change, or remove the domain after the workspace is created. | [optional] 
**name** | **str** | A short, descriptive name for the workspace. | 
**policy_id** | **str** | The ID of the [policy](/docs/v3/agent-accounts/policies-rules-lists/) to attach to the workspace. | [optional] 
**rule_ids** | **List[str]** | The IDs of any [rules](/docs/v3/agent-accounts/policies-rules-lists/#rules) to attach to the workspace. | [optional] 

## Example

```python
from nylas_python_sdk.models.create_workspace_request import CreateWorkspaceRequest

# TODO update the JSON string below
json = "{}"
# create an instance of CreateWorkspaceRequest from a JSON string
create_workspace_request_instance = CreateWorkspaceRequest.from_json(json)
# print the JSON string representation of the object
print(CreateWorkspaceRequest.to_json())

# convert the object into a dict
create_workspace_request_dict = create_workspace_request_instance.to_dict()
# create an instance of CreateWorkspaceRequest from a dict
create_workspace_request_from_dict = CreateWorkspaceRequest.from_dict(create_workspace_request_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


