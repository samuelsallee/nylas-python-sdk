# AutogroupWorkspace200ResponseData


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**job_id** | **str** | The ID of the automatic grouping job. | [optional] 
**message** | **str** | Information about the background automatic grouping job. | [optional] 

## Example

```python
from nylas_python_sdk.models.autogroup_workspace200_response_data import AutogroupWorkspace200ResponseData

# TODO update the JSON string below
json = "{}"
# create an instance of AutogroupWorkspace200ResponseData from a JSON string
autogroup_workspace200_response_data_instance = AutogroupWorkspace200ResponseData.from_json(json)
# print the JSON string representation of the object
print(AutogroupWorkspace200ResponseData.to_json())

# convert the object into a dict
autogroup_workspace200_response_data_dict = autogroup_workspace200_response_data_instance.to_dict()
# create an instance of AutogroupWorkspace200ResponseData from a dict
autogroup_workspace200_response_data_from_dict = AutogroupWorkspace200ResponseData.from_dict(autogroup_workspace200_response_data_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


