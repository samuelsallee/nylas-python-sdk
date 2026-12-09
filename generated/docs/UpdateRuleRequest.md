# UpdateRuleRequest


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**name** | **str** |  | [optional] 
**description** | **str** |  | [optional] 
**priority** | **int** |  | [optional] 
**enabled** | **bool** |  | [optional] 
**trigger** | **str** | The trigger the rule listens for. Inbound rules accept only &#x60;from.*&#x60; conditions. Outbound rules accept &#x60;from.*&#x60;, &#x60;recipient.*&#x60;, and &#x60;outbound.type&#x60;. | [optional] 
**match** | [**UpdateRuleRequestMatch**](UpdateRuleRequestMatch.md) |  | [optional] 
**actions** | [**List[UpdateRuleRequestActionsInner]**](UpdateRuleRequestActionsInner.md) |  | [optional] 

## Example

```python
from nylas_python_sdk.models.update_rule_request import UpdateRuleRequest

# TODO update the JSON string below
json = "{}"
# create an instance of UpdateRuleRequest from a JSON string
update_rule_request_instance = UpdateRuleRequest.from_json(json)
# print the JSON string representation of the object
print(UpdateRuleRequest.to_json())

# convert the object into a dict
update_rule_request_dict = update_rule_request_instance.to_dict()
# create an instance of UpdateRuleRequest from a dict
update_rule_request_from_dict = UpdateRuleRequest.from_dict(update_rule_request_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


