# ManuallyAssignWorkspace200Response


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**request_id** | **str** | The request ID. | [optional] 
**data** | [**ManuallyAssignWorkspace200ResponseData**](ManuallyAssignWorkspace200ResponseData.md) |  | [optional] 

## Example

```python
from nylas_python_sdk.models.manually_assign_workspace200_response import ManuallyAssignWorkspace200Response

# TODO update the JSON string below
json = "{}"
# create an instance of ManuallyAssignWorkspace200Response from a JSON string
manually_assign_workspace200_response_instance = ManuallyAssignWorkspace200Response.from_json(json)
# print the JSON string representation of the object
print(ManuallyAssignWorkspace200Response.to_json())

# convert the object into a dict
manually_assign_workspace200_response_dict = manually_assign_workspace200_response_instance.to_dict()
# create an instance of ManuallyAssignWorkspace200Response from a dict
manually_assign_workspace200_response_from_dict = ManuallyAssignWorkspace200Response.from_dict(manually_assign_workspace200_response_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


