# AutogroupWorkspaceRequest


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**after_created_at** | **float** | Applies automatic grouping settings to grants created at or after the specified time, in seconds using the Unix timestamp format. | [optional] 
**invalid_also** | **bool** | When &#x60;true&#x60;, applies automatic grouping settings to both invalid and valid grants. When &#x60;false&#x60;, applies settings to valid grants only. | [optional] [default to False]
**specific_domain** | **str** | Applies automatic grouping settings to grants with the specified email domain only. | [optional] 

## Example

```python
from nylas_python_sdk.models.autogroup_workspace_request import AutogroupWorkspaceRequest

# TODO update the JSON string below
json = "{}"
# create an instance of AutogroupWorkspaceRequest from a JSON string
autogroup_workspace_request_instance = AutogroupWorkspaceRequest.from_json(json)
# print the JSON string representation of the object
print(AutogroupWorkspaceRequest.to_json())

# convert the object into a dict
autogroup_workspace_request_dict = autogroup_workspace_request_instance.to_dict()
# create an instance of AutogroupWorkspaceRequest from a dict
autogroup_workspace_request_from_dict = AutogroupWorkspaceRequest.from_dict(autogroup_workspace_request_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


