# CreateRuleRequest


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**name** | **str** | A human-readable name for the rule. | 
**description** | **str** |  | [optional] 
**priority** | **int** |  | [optional] [default to 10]
**enabled** | **bool** |  | [optional] [default to True]
**trigger** | **str** | When the rule is evaluated. &#x60;inbound&#x60; runs the rule on incoming messages; &#x60;outbound&#x60; runs the rule on sends before they&#39;re submitted to the email provider. Inbound rules accept only &#x60;from.*&#x60; conditions. Outbound rules accept &#x60;from.*&#x60;, &#x60;recipient.*&#x60;, and &#x60;outbound.type&#x60;. | [optional] [default to 'inbound']
**match** | [**CreateRuleRequestMatch**](CreateRuleRequestMatch.md) |  | 
**actions** | [**List[CreateRuleRequestActionsInner]**](CreateRuleRequestActionsInner.md) |  | 

## Example

```python
from nylas_python_sdk.models.create_rule_request import CreateRuleRequest

# TODO update the JSON string below
json = "{}"
# create an instance of CreateRuleRequest from a JSON string
create_rule_request_instance = CreateRuleRequest.from_json(json)
# print the JSON string representation of the object
print(CreateRuleRequest.to_json())

# convert the object into a dict
create_rule_request_dict = create_rule_request_instance.to_dict()
# create an instance of CreateRuleRequest from a dict
create_rule_request_from_dict = CreateRuleRequest.from_dict(create_rule_request_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


