# AutogroupWorkspace429Response


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**error** | **str** | A short description of the error. | [optional] 
**message** | **str** | Details about the rate limit. | [optional] 

## Example

```python
from nylas_python_sdk.models.autogroup_workspace429_response import AutogroupWorkspace429Response

# TODO update the JSON string below
json = "{}"
# create an instance of AutogroupWorkspace429Response from a JSON string
autogroup_workspace429_response_instance = AutogroupWorkspace429Response.from_json(json)
# print the JSON string representation of the object
print(AutogroupWorkspace429Response.to_json())

# convert the object into a dict
autogroup_workspace429_response_dict = autogroup_workspace429_response_instance.to_dict()
# create an instance of AutogroupWorkspace429Response from a dict
autogroup_workspace429_response_from_dict = AutogroupWorkspace429Response.from_dict(autogroup_workspace429_response_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


