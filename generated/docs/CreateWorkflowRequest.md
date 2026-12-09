# CreateWorkflowRequest


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**delay** | **int** | The number of minutes between a &#x60;trigger_event&#x60; being met and the workflow sending a message. | [optional] [default to 0]
**is_enabled** | **bool** | When &#x60;true&#x60;, indicates that the workflow is enabled. | [optional] [default to True]
**name** | **str** | The name of the workflow. | 
**template_id** | **str** | The ID of the email template the workflow uses. | 
**trigger_event** | **str** | The event which triggers the workflow.  &#x60;grant.expired&#x60; and &#x60;grant.deleted&#x60; require a &#x60;from&#x60; sender address, because the grant that triggered them can no longer send email. Every other trigger accepts a workflow without one.  Workflows have no condition or filter field, so an enabled workflow sends for every matching event in its scope. High-volume triggers such as &#x60;message.opened&#x60; fire for every open of every tracked message the workflow covers. | 
**var_from** | [**CreateWorkflowRequestFrom**](CreateWorkflowRequestFrom.md) |  | [optional] 

## Example

```python
from nylas_python_sdk.models.create_workflow_request import CreateWorkflowRequest

# TODO update the JSON string below
json = "{}"
# create an instance of CreateWorkflowRequest from a JSON string
create_workflow_request_instance = CreateWorkflowRequest.from_json(json)
# print the JSON string representation of the object
print(CreateWorkflowRequest.to_json())

# convert the object into a dict
create_workflow_request_dict = create_workflow_request_instance.to_dict()
# create an instance of CreateWorkflowRequest from a dict
create_workflow_request_from_dict = CreateWorkflowRequest.from_dict(create_workflow_request_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


