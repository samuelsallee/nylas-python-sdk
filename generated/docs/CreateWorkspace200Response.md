# CreateWorkspace200Response


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**request_id** | **str** | The request ID. | [optional] 
**data** | [**WorkspaceObject**](WorkspaceObject.md) |  | [optional] 

## Example

```python
from nylas_python_sdk.models.create_workspace200_response import CreateWorkspace200Response

# TODO update the JSON string below
json = "{}"
# create an instance of CreateWorkspace200Response from a JSON string
create_workspace200_response_instance = CreateWorkspace200Response.from_json(json)
# print the JSON string representation of the object
print(CreateWorkspace200Response.to_json())

# convert the object into a dict
create_workspace200_response_dict = create_workspace200_response_instance.to_dict()
# create an instance of CreateWorkspace200Response from a dict
create_workspace200_response_from_dict = CreateWorkspace200Response.from_dict(create_workspace200_response_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


