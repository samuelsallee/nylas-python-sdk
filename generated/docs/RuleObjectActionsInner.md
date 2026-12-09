# RuleObjectActionsInner


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**type** | **str** | The action to take on the matching message or send. &#x60;block&#x60; rejects inbound mail at the SMTP level or rejects an outbound send before provider submission. &#x60;mark_as_spam&#x60; routes the message or stored sent copy to the spam folder, &#x60;assign_to_folder&#x60; files it in the folder named in &#x60;value&#x60;, and the remaining actions modify the message state. | [optional] 
**value** | **str** | Required when &#x60;type&#x60; is &#x60;assign_to_folder&#x60; — the target folder by name. Use a custom folder&#39;s name (or its full path for a nested folder, e.g. &#x60;Clients/Acme&#x60;), or a system folder name (&#x60;Inbox&#x60;, &#x60;Sent&#x60;, &#x60;Trash&#x60;, &#x60;Junk&#x60;, &#x60;Archive&#x60;). &#x60;Drafts&#x60; in any letter case returns a &#x60;400&#x60; error. The name is resolved when the rule runs, so a reference to a folder that doesn&#39;t exist is skipped. Optional for other action types. | [optional] 

## Example

```python
from nylas_python_sdk.models.rule_object_actions_inner import RuleObjectActionsInner

# TODO update the JSON string below
json = "{}"
# create an instance of RuleObjectActionsInner from a JSON string
rule_object_actions_inner_instance = RuleObjectActionsInner.from_json(json)
# print the JSON string representation of the object
print(RuleObjectActionsInner.to_json())

# convert the object into a dict
rule_object_actions_inner_dict = rule_object_actions_inner_instance.to_dict()
# create an instance of RuleObjectActionsInner from a dict
rule_object_actions_inner_from_dict = RuleObjectActionsInner.from_dict(rule_object_actions_inner_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


