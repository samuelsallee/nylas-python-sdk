# UpdateRuleRequestActionsInner


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**type** | **str** |  | [optional] 
**value** | **str** | Required when &#x60;type&#x60; is &#x60;assign_to_folder&#x60; — the target folder by name. Use a custom folder&#39;s name (or its full path for a nested folder, e.g. &#x60;Clients/Acme&#x60;), or a system folder name (&#x60;Inbox&#x60;, &#x60;Sent&#x60;, &#x60;Trash&#x60;, &#x60;Junk&#x60;, &#x60;Archive&#x60;). &#x60;Drafts&#x60; in any letter case returns a &#x60;400&#x60; error. | [optional] 

## Example

```python
from nylas_python_sdk.models.update_rule_request_actions_inner import UpdateRuleRequestActionsInner

# TODO update the JSON string below
json = "{}"
# create an instance of UpdateRuleRequestActionsInner from a JSON string
update_rule_request_actions_inner_instance = UpdateRuleRequestActionsInner.from_json(json)
# print the JSON string representation of the object
print(UpdateRuleRequestActionsInner.to_json())

# convert the object into a dict
update_rule_request_actions_inner_dict = update_rule_request_actions_inner_instance.to_dict()
# create an instance of UpdateRuleRequestActionsInner from a dict
update_rule_request_actions_inner_from_dict = UpdateRuleRequestActionsInner.from_dict(update_rule_request_actions_inner_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


