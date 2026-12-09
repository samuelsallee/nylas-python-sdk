# RuleObjectMatchConditionsInner


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**var_field** | **str** | The field to match against. &#x60;from.*&#x60; fields match the normalized sender and are valid on both triggers: &#x60;from.address&#x60; is the full sender email, &#x60;from.domain&#x60; is the domain portion, and &#x60;from.tld&#x60; is the top-level domain. &#x60;recipient.*&#x60; fields are valid only on &#x60;outbound&#x60; rules and match against **any** recipient — including To, CC, BCC, and SMTP envelope recipients. For &#x60;is_not&#x60;, the condition is true only when **no** recipient matches. &#x60;outbound.type&#x60; is valid only on &#x60;outbound&#x60; rules and classifies the send as &#x60;compose&#x60; (a fresh message) or &#x60;reply&#x60; (a reply to an existing thread). The type is derived as &#x60;reply&#x60; when the send includes &#x60;reply_to_message_id&#x60; or the raw MIME contains &#x60;In-Reply-To&#x60; or &#x60;References&#x60; headers; otherwise it&#39;s &#x60;compose&#x60;. | [optional] 
**operator** | **str** | How to compare the field value. Use &#x60;is&#x60; for an exact match, &#x60;is_not&#x60; for the inverse, &#x60;contains&#x60; for substring matching, or &#x60;in_list&#x60; to check against one or more List resources. String matching is case-insensitive. The &#x60;outbound.type&#x60; field accepts only &#x60;is&#x60; and &#x60;is_not&#x60; — &#x60;contains&#x60; and &#x60;in_list&#x60; are rejected. | [optional] 
**value** | [**RuleObjectMatchConditionsInnerValue**](RuleObjectMatchConditionsInnerValue.md) |  | [optional] 

## Example

```python
from nylas_python_sdk.models.rule_object_match_conditions_inner import RuleObjectMatchConditionsInner

# TODO update the JSON string below
json = "{}"
# create an instance of RuleObjectMatchConditionsInner from a JSON string
rule_object_match_conditions_inner_instance = RuleObjectMatchConditionsInner.from_json(json)
# print the JSON string representation of the object
print(RuleObjectMatchConditionsInner.to_json())

# convert the object into a dict
rule_object_match_conditions_inner_dict = rule_object_match_conditions_inner_instance.to_dict()
# create an instance of RuleObjectMatchConditionsInner from a dict
rule_object_match_conditions_inner_from_dict = RuleObjectMatchConditionsInner.from_dict(rule_object_match_conditions_inner_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


