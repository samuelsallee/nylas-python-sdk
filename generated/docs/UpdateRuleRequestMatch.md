# UpdateRuleRequestMatch


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**operator** | **str** | Optional. When omitted, the rule defaults to &#x60;all&#x60;. | [optional] 
**conditions** | [**List[UpdateRuleRequestMatchConditionsInner]**](UpdateRuleRequestMatchConditionsInner.md) |  | [optional] 

## Example

```python
from nylas_python_sdk.models.update_rule_request_match import UpdateRuleRequestMatch

# TODO update the JSON string below
json = "{}"
# create an instance of UpdateRuleRequestMatch from a JSON string
update_rule_request_match_instance = UpdateRuleRequestMatch.from_json(json)
# print the JSON string representation of the object
print(UpdateRuleRequestMatch.to_json())

# convert the object into a dict
update_rule_request_match_dict = update_rule_request_match_instance.to_dict()
# create an instance of UpdateRuleRequestMatch from a dict
update_rule_request_match_from_dict = UpdateRuleRequestMatch.from_dict(update_rule_request_match_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


