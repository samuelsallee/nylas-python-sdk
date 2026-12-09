# CreateRuleRequestActionsInner


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**type** | **str** |  | 
**value** | **str** | Required when &#x60;type&#x60; is &#x60;assign_to_folder&#x60; — the target folder by name. Use a custom folder&#39;s name (or its full path for a nested folder, e.g. &#x60;Clients/Acme&#x60;), or a system folder name (&#x60;Inbox&#x60;, &#x60;Sent&#x60;, &#x60;Trash&#x60;, &#x60;Junk&#x60;, &#x60;Archive&#x60;). &#x60;Drafts&#x60; in any letter case returns a &#x60;400&#x60; error. | [optional] 

## Example

```python
from nylas_python_sdk.models.create_rule_request_actions_inner import CreateRuleRequestActionsInner

# TODO update the JSON string below
json = "{}"
# create an instance of CreateRuleRequestActionsInner from a JSON string
create_rule_request_actions_inner_instance = CreateRuleRequestActionsInner.from_json(json)
# print the JSON string representation of the object
print(CreateRuleRequestActionsInner.to_json())

# convert the object into a dict
create_rule_request_actions_inner_dict = create_rule_request_actions_inner_instance.to_dict()
# create an instance of CreateRuleRequestActionsInner from a dict
create_rule_request_actions_inner_from_dict = CreateRuleRequestActionsInner.from_dict(create_rule_request_actions_inner_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


