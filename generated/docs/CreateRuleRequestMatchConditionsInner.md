# CreateRuleRequestMatchConditionsInner


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**var_field** | **str** | The field to match against. &#x60;from.*&#x60; fields match the normalized sender address, domain, or top-level domain. Inbound rules accept only &#x60;from.*&#x60;. Outbound rules also accept &#x60;recipient.*&#x60; and &#x60;outbound.type&#x60;. For outbound rules, &#x60;recipient.*&#x60; matches against any recipient — To, CC, BCC, and SMTP envelope recipients. &#x60;outbound.type&#x60; classifies the send as &#x60;compose&#x60; (new message) or &#x60;reply&#x60; (replying to an existing thread). | 
**operator** | **str** | How to compare the field value. &#x60;outbound.type&#x60; supports only &#x60;is&#x60; and &#x60;is_not&#x60;; &#x60;contains&#x60; and &#x60;in_list&#x60; are rejected for that field. | 
**value** | [**CreateRuleRequestMatchConditionsInnerValue**](CreateRuleRequestMatchConditionsInnerValue.md) |  | 

## Example

```python
from nylas_python_sdk.models.create_rule_request_match_conditions_inner import CreateRuleRequestMatchConditionsInner

# TODO update the JSON string below
json = "{}"
# create an instance of CreateRuleRequestMatchConditionsInner from a JSON string
create_rule_request_match_conditions_inner_instance = CreateRuleRequestMatchConditionsInner.from_json(json)
# print the JSON string representation of the object
print(CreateRuleRequestMatchConditionsInner.to_json())

# convert the object into a dict
create_rule_request_match_conditions_inner_dict = create_rule_request_match_conditions_inner_instance.to_dict()
# create an instance of CreateRuleRequestMatchConditionsInner from a dict
create_rule_request_match_conditions_inner_from_dict = CreateRuleRequestMatchConditionsInner.from_dict(create_rule_request_match_conditions_inner_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


