# AutogroupWorkspace200Response


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**request_id** | **str** | The request ID. | [optional] 
**data** | [**AutogroupWorkspace200ResponseData**](AutogroupWorkspace200ResponseData.md) |  | [optional] 

## Example

```python
from nylas_python_sdk.models.autogroup_workspace200_response import AutogroupWorkspace200Response

# TODO update the JSON string below
json = "{}"
# create an instance of AutogroupWorkspace200Response from a JSON string
autogroup_workspace200_response_instance = AutogroupWorkspace200Response.from_json(json)
# print the JSON string representation of the object
print(AutogroupWorkspace200Response.to_json())

# convert the object into a dict
autogroup_workspace200_response_dict = autogroup_workspace200_response_instance.to_dict()
# create an instance of AutogroupWorkspace200Response from a dict
autogroup_workspace200_response_from_dict = AutogroupWorkspace200Response.from_dict(autogroup_workspace200_response_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


