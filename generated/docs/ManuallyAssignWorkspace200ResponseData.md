# ManuallyAssignWorkspace200ResponseData


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**application_id** | **str** | The ID of the Nylas application associated with the workspace. | [optional] 
**domain** | **str** | The email domain associated with the workspace. This is an empty string if the workspace has no domain. | [optional] 
**grants_assigned** | **List[str]** | A list of grant IDs assigned to the workspace. This is &#x60;null&#x60; if Nylas assigned no grants. | [optional] 
**grants_removed** | **List[str]** | A list of grant IDs removed from the workspace. This is &#x60;null&#x60; if Nylas removed no grants. | [optional] 
**workspace_id** | **str** | The ID of the workspace that was updated. | [optional] 

## Example

```python
from nylas_python_sdk.models.manually_assign_workspace200_response_data import ManuallyAssignWorkspace200ResponseData

# TODO update the JSON string below
json = "{}"
# create an instance of ManuallyAssignWorkspace200ResponseData from a JSON string
manually_assign_workspace200_response_data_instance = ManuallyAssignWorkspace200ResponseData.from_json(json)
# print the JSON string representation of the object
print(ManuallyAssignWorkspace200ResponseData.to_json())

# convert the object into a dict
manually_assign_workspace200_response_data_dict = manually_assign_workspace200_response_data_instance.to_dict()
# create an instance of ManuallyAssignWorkspace200ResponseData from a dict
manually_assign_workspace200_response_data_from_dict = ManuallyAssignWorkspace200ResponseData.from_dict(manually_assign_workspace200_response_data_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


