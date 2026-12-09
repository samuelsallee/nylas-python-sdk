# UpdateRuleRequestMatchConditionsInnerValue

For `in_list`, pass an array of 1 to 10 List IDs. For `outbound.type`, pass `compose` or `reply` (normalized to lowercase). A string value can be at most 500 bytes.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------

## Example

```python
from nylas_python_sdk.models.update_rule_request_match_conditions_inner_value import UpdateRuleRequestMatchConditionsInnerValue

# TODO update the JSON string below
json = "{}"
# create an instance of UpdateRuleRequestMatchConditionsInnerValue from a JSON string
update_rule_request_match_conditions_inner_value_instance = UpdateRuleRequestMatchConditionsInnerValue.from_json(json)
# print the JSON string representation of the object
print(UpdateRuleRequestMatchConditionsInnerValue.to_json())

# convert the object into a dict
update_rule_request_match_conditions_inner_value_dict = update_rule_request_match_conditions_inner_value_instance.to_dict()
# create an instance of UpdateRuleRequestMatchConditionsInnerValue from a dict
update_rule_request_match_conditions_inner_value_from_dict = UpdateRuleRequestMatchConditionsInnerValue.from_dict(update_rule_request_match_conditions_inner_value_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


