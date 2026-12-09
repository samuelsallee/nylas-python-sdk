# RuleObjectMatchConditionsInnerValue

The value to compare the field against. For `is`, `is_not`, and `contains`, this is a string of at most 500 bytes. For `in_list`, this is an array of 1 to 10 List IDs. For `outbound.type`, this is `compose` or `reply`. Values are normalized to lowercase on write.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------

## Example

```python
from nylas_python_sdk.models.rule_object_match_conditions_inner_value import RuleObjectMatchConditionsInnerValue

# TODO update the JSON string below
json = "{}"
# create an instance of RuleObjectMatchConditionsInnerValue from a JSON string
rule_object_match_conditions_inner_value_instance = RuleObjectMatchConditionsInnerValue.from_json(json)
# print the JSON string representation of the object
print(RuleObjectMatchConditionsInnerValue.to_json())

# convert the object into a dict
rule_object_match_conditions_inner_value_dict = rule_object_match_conditions_inner_value_instance.to_dict()
# create an instance of RuleObjectMatchConditionsInnerValue from a dict
rule_object_match_conditions_inner_value_from_dict = RuleObjectMatchConditionsInnerValue.from_dict(rule_object_match_conditions_inner_value_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


