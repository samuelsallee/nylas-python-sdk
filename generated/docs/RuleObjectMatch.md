# RuleObjectMatch

Defines the conditions that must be met for the rule to apply.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**operator** | **str** | How conditions are combined. Use &#x60;any&#x60; to match when any condition is true (OR), or &#x60;all&#x60; to require every condition to be true (AND). When omitted, the rule defaults to &#x60;all&#x60;. | [optional] 
**conditions** | [**List[RuleObjectMatchConditionsInner]**](RuleObjectMatchConditionsInner.md) | The list of conditions to evaluate. A rule has 1 to 50 conditions. | [optional] 

## Example

```python
from nylas_python_sdk.models.rule_object_match import RuleObjectMatch

# TODO update the JSON string below
json = "{}"
# create an instance of RuleObjectMatch from a JSON string
rule_object_match_instance = RuleObjectMatch.from_json(json)
# print the JSON string representation of the object
print(RuleObjectMatch.to_json())

# convert the object into a dict
rule_object_match_dict = rule_object_match_instance.to_dict()
# create an instance of RuleObjectMatch from a dict
rule_object_match_from_dict = RuleObjectMatch.from_dict(rule_object_match_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


