# GrantRuleEvaluationObject

An audit record of a single rule-engine evaluation against an inbound message, SMTP envelope, or outbound send for a grant. Rule evaluations are created automatically during inbound processing and outbound send handling when at least one rule matches, and can be listed to trace which rules matched, what input was considered, and which actions were applied.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**id** | **str** | Globally unique identifier for this evaluation record (UUID). | [optional] 
**grant_id** | **str** | The grant this evaluation belongs to (UUID). | [optional] 
**message_id** | **str** | The inbound message or stored sent copy associated with this evaluation (UUID). Omitted when no message record exists: for &#x60;smtp_rcpt&#x60; evaluations, when an inbound message was blocked, and when an outbound send was blocked before storage or no sent copy was stored. | [optional] 
**evaluated_at** | **int** | When the evaluation occurred, in seconds using the Unix timestamp format. | [optional] 
**evaluation_stage** | **str** | Where in the processing pipeline the evaluation happened. &#x60;smtp_rcpt&#x60; means the evaluation ran during SMTP RCPT TO processing (before the message was accepted), and &#x60;message_id&#x60; is omitted in this case. &#x60;inbox_processing&#x60; means the evaluation ran after the message was accepted and during inbox processing, and &#x60;message_id&#x60; is present unless the message was blocked. &#x60;outbound_send&#x60; means the evaluation ran for an outbound send; &#x60;message_id&#x60; is present when a sent copy was stored, and omitted when the send was blocked before storage or no sent copy was stored. | [optional] 
**evaluation_input** | [**GrantRuleEvaluationObjectEvaluationInput**](GrantRuleEvaluationObjectEvaluationInput.md) |  | [optional] 
**applied_actions** | [**GrantRuleEvaluationObjectAppliedActions**](GrantRuleEvaluationObjectAppliedActions.md) |  | [optional] 
**matched_rule_ids** | **List[str]** | IDs of the rules that matched during this evaluation. A record is created only when at least one rule matched. When &#x60;applied_actions.blocked_by_evaluation_error&#x60; is &#x60;true&#x60;, this lists the rules that could not be evaluated. | [optional] 
**application_id** | **str** | The application this evaluation belongs to (UUID). Read-only; derived from the authenticated API key. | [optional] 
**organization_id** | **str** | The Nylas organization this evaluation belongs to (UUID). Read-only; derived from the authenticated API key. | [optional] 
**created_at** | **int** | When the evaluation record was created, in seconds using the Unix timestamp format. | [optional] 
**updated_at** | **int** | When the evaluation record was last updated, in seconds using the Unix timestamp format. | [optional] 

## Example

```python
from nylas_python_sdk.models.grant_rule_evaluation_object import GrantRuleEvaluationObject

# TODO update the JSON string below
json = "{}"
# create an instance of GrantRuleEvaluationObject from a JSON string
grant_rule_evaluation_object_instance = GrantRuleEvaluationObject.from_json(json)
# print the JSON string representation of the object
print(GrantRuleEvaluationObject.to_json())

# convert the object into a dict
grant_rule_evaluation_object_dict = grant_rule_evaluation_object_instance.to_dict()
# create an instance of GrantRuleEvaluationObject from a dict
grant_rule_evaluation_object_from_dict = GrantRuleEvaluationObject.from_dict(grant_rule_evaluation_object_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


