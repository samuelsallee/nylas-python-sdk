# WorkflowFrom

Details of the sender if the workflow uses transactional send.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**email** | **str** | The email address of the sender. &#x60;null&#x60; if the workflow sets only a sender name. | [optional] 
**name** | **str** | The name of the sender. An empty string if the workflow sets only a sender email address. | [optional] 

## Example

```python
from nylas_python_sdk.models.workflow_from import WorkflowFrom

# TODO update the JSON string below
json = "{}"
# create an instance of WorkflowFrom from a JSON string
workflow_from_instance = WorkflowFrom.from_json(json)
# print the JSON string representation of the object
print(WorkflowFrom.to_json())

# convert the object into a dict
workflow_from_dict = workflow_from_instance.to_dict()
# create an instance of WorkflowFrom from a dict
workflow_from_from_dict = WorkflowFrom.from_dict(workflow_from_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


