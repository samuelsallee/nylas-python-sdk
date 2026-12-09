# Workflow

A custom workflow that sends messages from a template when certain events are triggered.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**app_id** | **str** | The ID of the Nylas application that owns the workflow. Returned for both application-level and grant-level workflows. | [optional] 
**date_created** | **int** | When the workflow was created, in seconds using the Unix timestamp format. | 
**delay** | **int** | The number of minutes between a &#x60;trigger_event&#x60; being met and the workflow sending a message. | 
**grant_id** | **str** | The ID of the grant associated with the workflow. &#x60;null&#x60; for application-level workflows. | [optional] 
**id** | **str** | The ID of the workflow. | 
**is_enabled** | **bool** | When &#x60;true&#x60;, indicates that the workflow is enabled. | 
**name** | **str** | The name of the workflow. | 
**template_id** | **str** | The ID of the email template the workflow uses. | 
**trigger_event** | **str** | The event which triggers the workflow.  &#x60;grant.expired&#x60; and &#x60;grant.deleted&#x60; require a &#x60;from&#x60; sender address, because the grant that triggered them can no longer send email. Every other trigger accepts a workflow without one.  Workflows have no condition or filter field, so an enabled workflow sends for every matching event in its scope. High-volume triggers such as &#x60;message.opened&#x60; fire for every open of every tracked message the workflow covers. | 
**var_from** | [**WorkflowFrom**](WorkflowFrom.md) |  | [optional] 

## Example

```python
from nylas_python_sdk.models.workflow import Workflow

# TODO update the JSON string below
json = "{}"
# create an instance of Workflow from a JSON string
workflow_instance = Workflow.from_json(json)
# print the JSON string representation of the object
print(Workflow.to_json())

# convert the object into a dict
workflow_dict = workflow_instance.to_dict()
# create an instance of Workflow from a dict
workflow_from_dict = Workflow.from_dict(workflow_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


