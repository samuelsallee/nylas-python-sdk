# CreateRuleRequestMatch


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**operator** | **str** | Optional. When omitted, the rule defaults to &#x60;all&#x60;. | [optional] 
**conditions** | [**List[CreateRuleRequestMatchConditionsInner]**](CreateRuleRequestMatchConditionsInner.md) |  | 

## Example

```python
from nylas_python_sdk.models.create_rule_request_match import CreateRuleRequestMatch

# TODO update the JSON string below
json = "{}"
# create an instance of CreateRuleRequestMatch from a JSON string
create_rule_request_match_instance = CreateRuleRequestMatch.from_json(json)
# print the JSON string representation of the object
print(CreateRuleRequestMatch.to_json())

# convert the object into a dict
create_rule_request_match_dict = create_rule_request_match_instance.to_dict()
# create an instance of CreateRuleRequestMatch from a dict
create_rule_request_match_from_dict = CreateRuleRequestMatch.from_dict(create_rule_request_match_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


