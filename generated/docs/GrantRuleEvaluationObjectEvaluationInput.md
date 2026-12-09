# GrantRuleEvaluationObjectEvaluationInput

The normalized sender, recipient, and send-type data that rules were matched against.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**from_address** | **str** | The normalized sender email address. | [optional] 
**from_domain** | **str** | The normalized domain portion of the sender address. | [optional] 
**from_tld** | **str** | The normalized top-level domain of the sender address. | [optional] 
**recipient_addresses** | **List[str]** | Outbound recipient email addresses considered during rule evaluation. | [optional] 
**recipient_domains** | **List[str]** | Outbound recipient domains considered during rule evaluation. | [optional] 
**recipient_tlds** | **List[str]** | Outbound recipient top-level domains considered during rule evaluation. | [optional] 
**outbound_type** | **str** | Outbound send classification used during rule evaluation. | [optional] 

## Example

```python
from nylas_python_sdk.models.grant_rule_evaluation_object_evaluation_input import GrantRuleEvaluationObjectEvaluationInput

# TODO update the JSON string below
json = "{}"
# create an instance of GrantRuleEvaluationObjectEvaluationInput from a JSON string
grant_rule_evaluation_object_evaluation_input_instance = GrantRuleEvaluationObjectEvaluationInput.from_json(json)
# print the JSON string representation of the object
print(GrantRuleEvaluationObjectEvaluationInput.to_json())

# convert the object into a dict
grant_rule_evaluation_object_evaluation_input_dict = grant_rule_evaluation_object_evaluation_input_instance.to_dict()
# create an instance of GrantRuleEvaluationObjectEvaluationInput from a dict
grant_rule_evaluation_object_evaluation_input_from_dict = GrantRuleEvaluationObjectEvaluationInput.from_dict(grant_rule_evaluation_object_evaluation_input_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


