# UpdateRuleRequestMatchConditionsInner


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**var_field** | **str** | &#x60;from.*&#x60; fields match the normalized sender and are valid on both triggers. &#x60;recipient.*&#x60; fields and &#x60;outbound.type&#x60; apply only to &#x60;outbound&#x60; rules. &#x60;recipient.*&#x60; matches any recipient on the send, including To, CC, BCC, and SMTP envelope recipients. | [optional] 
**operator** | **str** | &#x60;outbound.type&#x60; accepts only &#x60;is&#x60; and &#x60;is_not&#x60;. | [optional] 
**value** | [**UpdateRuleRequestMatchConditionsInnerValue**](UpdateRuleRequestMatchConditionsInnerValue.md) |  | [optional] 

## Example

```python
from nylas_python_sdk.models.update_rule_request_match_conditions_inner import UpdateRuleRequestMatchConditionsInner

# TODO update the JSON string below
json = "{}"
# create an instance of UpdateRuleRequestMatchConditionsInner from a JSON string
update_rule_request_match_conditions_inner_instance = UpdateRuleRequestMatchConditionsInner.from_json(json)
# print the JSON string representation of the object
print(UpdateRuleRequestMatchConditionsInner.to_json())

# convert the object into a dict
update_rule_request_match_conditions_inner_dict = update_rule_request_match_conditions_inner_instance.to_dict()
# create an instance of UpdateRuleRequestMatchConditionsInner from a dict
update_rule_request_match_conditions_inner_from_dict = UpdateRuleRequestMatchConditionsInner.from_dict(update_rule_request_match_conditions_inner_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


