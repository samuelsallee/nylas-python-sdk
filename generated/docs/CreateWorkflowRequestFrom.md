# CreateWorkflowRequestFrom

Details of the sender if the workflow should use [transactional send](/docs/reference/api/transactional-send/). If not provided, the sender will be the grant associated with the trigger event.  A workflow with `from.email` must use an application-level template. On a grant-level workflow, if `template_id` points to a grant-level template, the request returns `400` with the message `a Workflow with a from email must use an application-level template`.  An application-level workflow accepts only application-level templates. If `template_id` points to a grant-level template, the request returns `404` with the message `template not found`.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**email** | **str** | The email address of the sender. The address must use a [verified domain](/docs/v3/email/domains/) registered to your organization. The request returns &#x60;400&#x60; if the domain isn&#39;t verified, and &#x60;403&#x60; if the domain is disabled. | [optional] 
**name** | **str** | The name of the sender. | [optional] 

## Example

```python
from nylas_python_sdk.models.create_workflow_request_from import CreateWorkflowRequestFrom

# TODO update the JSON string below
json = "{}"
# create an instance of CreateWorkflowRequestFrom from a JSON string
create_workflow_request_from_instance = CreateWorkflowRequestFrom.from_json(json)
# print the JSON string representation of the object
print(CreateWorkflowRequestFrom.to_json())

# convert the object into a dict
create_workflow_request_from_dict = create_workflow_request_from_instance.to_dict()
# create an instance of CreateWorkflowRequestFrom from a dict
create_workflow_request_from_from_dict = CreateWorkflowRequestFrom.from_dict(create_workflow_request_from_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


