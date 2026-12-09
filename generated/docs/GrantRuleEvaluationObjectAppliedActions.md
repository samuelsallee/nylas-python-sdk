# GrantRuleEvaluationObjectAppliedActions

The actions that were applied as a result of matching rules. For `inbox_processing` and `smtp_rcpt` records, `blocked`, `marked_as_spam`, `marked_as_read`, `marked_starred`, `archived`, and `trashed` are always present as `true` or `false`. For `outbound_send` records, only the actions that were applied are present, as `true`.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**blocked** | **bool** | The inbound message or outbound send was blocked and not delivered. Terminal action. | [optional] 
**blocked_by_evaluation_error** | **bool** | Present only when &#x60;true&#x60;. The block was applied because rule evaluation failed, not because a rule matched. | [optional] 
**marked_as_spam** | **bool** | The message or stored sent copy was moved to the junk/spam folder. | [optional] 
**marked_as_read** | **bool** | The message or stored sent copy was automatically marked as read. | [optional] 
**marked_starred** | **bool** | The message or stored sent copy was automatically starred. | [optional] 
**archived** | **bool** | The message or stored sent copy was archived. | [optional] 
**trashed** | **bool** | The message or stored sent copy was moved to trash. | [optional] 
**folder_ids** | **List[str]** | IDs of the custom folders the message or stored sent copy was assigned to. | [optional] 

## Example

```python
from nylas_python_sdk.models.grant_rule_evaluation_object_applied_actions import GrantRuleEvaluationObjectAppliedActions

# TODO update the JSON string below
json = "{}"
# create an instance of GrantRuleEvaluationObjectAppliedActions from a JSON string
grant_rule_evaluation_object_applied_actions_instance = GrantRuleEvaluationObjectAppliedActions.from_json(json)
# print the JSON string representation of the object
print(GrantRuleEvaluationObjectAppliedActions.to_json())

# convert the object into a dict
grant_rule_evaluation_object_applied_actions_dict = grant_rule_evaluation_object_applied_actions_instance.to_dict()
# create an instance of GrantRuleEvaluationObjectAppliedActions from a dict
grant_rule_evaluation_object_applied_actions_from_dict = GrantRuleEvaluationObjectAppliedActions.from_dict(grant_rule_evaluation_object_applied_actions_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


