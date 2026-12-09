# UpdateWorkflowRequest


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**delay** | **int** | The number of minutes between a &#x60;trigger_event&#x60; being met and the workflow sending a message. | [optional] 
**is_enabled** | **bool** | When &#x60;true&#x60;, indicates that the workflow is enabled. | [optional] 
**name** | **str** | The name of the workflow. | [optional] 
**template_id** | **str** | The ID of the email template the workflow uses. | [optional] 
**trigger_event** | **str** | The event which triggers the workflow.  &#x60;grant.expired&#x60; and &#x60;grant.deleted&#x60; require a &#x60;from&#x60; sender address, because the grant that triggered them can no longer send email. Every other trigger accepts a workflow without one.  Workflows have no condition or filter field, so an enabled workflow sends for every matching event in its scope. High-volume triggers such as &#x60;message.opened&#x60; fire for every open of every tracked message the workflow covers. | [optional] 
**var_from** | [**CreateWorkflowRequestFrom**](CreateWorkflowRequestFrom.md) |  | [optional] 

## Example

```python
from nylas_python_sdk.models.update_workflow_request import UpdateWorkflowRequest

# TODO update the JSON string below
json = "{}"
# create an instance of UpdateWorkflowRequest from a JSON string
update_workflow_request_instance = UpdateWorkflowRequest.from_json(json)
# print the JSON string representation of the object
print(UpdateWorkflowRequest.to_json())

# convert the object into a dict
update_workflow_request_dict = update_workflow_request_instance.to_dict()
# create an instance of UpdateWorkflowRequest from a dict
update_workflow_request_from_dict = UpdateWorkflowRequest.from_dict(update_workflow_request_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


