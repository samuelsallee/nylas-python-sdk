# RuleObject


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**id** | **str** | Globally unique identifier for the rule (UUID). | [optional] 
**name** | **str** | A human-readable name for the rule. 1–256 characters. Required on create. | [optional] 
**description** | **str** | An optional description of what the rule does. | [optional] 
**priority** | **int** | Execution order for the rule. Lower numbers run first. Must be between &#x60;0&#x60; and &#x60;1000&#x60;. Defaults to &#x60;10&#x60;. | [optional] [default to 10]
**enabled** | **bool** | Whether the rule is active. Defaults to &#x60;true&#x60;. | [optional] [default to True]
**trigger** | **str** | When the rule is evaluated. &#x60;inbound&#x60; rules run on incoming messages. &#x60;outbound&#x60; rules run on sends before the message is submitted to the email provider — an &#x60;outbound&#x60; rule with a &#x60;block&#x60; action rejects the send with HTTP 403 and no message is delivered. Non-blocking actions (&#x60;mark_as_spam&#x60;, &#x60;archive&#x60;, &#x60;mark_as_read&#x60;, &#x60;mark_as_starred&#x60;, &#x60;assign_to_folder&#x60;, &#x60;trash&#x60;) on outbound rules apply to the stored sent copy. Inbound and outbound rules are isolated: inbound rules never run during sends, and outbound rules never run on receipt. | [optional] [default to 'inbound']
**match** | [**RuleObjectMatch**](RuleObjectMatch.md) |  | [optional] 
**actions** | [**List[RuleObjectActionsInner]**](RuleObjectActionsInner.md) | The actions to perform when the rule matches. A rule has 1 to 20 actions. The &#x60;block&#x60; action cannot be combined with other actions — it is terminal. | [optional] 
**application_id** | **str** | The ID of the application that owns the rule. Read-only; derived from the authenticated API key. | [optional] 
**organization_id** | **str** | The ID of the Nylas organization that owns the rule. Read-only; derived from the authenticated API key. | [optional] 
**created_at** | **int** | When the rule was created, in seconds using the Unix timestamp format. | [optional] 
**updated_at** | **int** | When the rule was last updated, in seconds using the Unix timestamp format. | [optional] 

## Example

```python
from nylas_python_sdk.models.rule_object import RuleObject

# TODO update the JSON string below
json = "{}"
# create an instance of RuleObject from a JSON string
rule_object_instance = RuleObject.from_json(json)
# print the JSON string representation of the object
print(RuleObject.to_json())

# convert the object into a dict
rule_object_dict = rule_object_instance.to_dict()
# create an instance of RuleObject from a dict
rule_object_from_dict = RuleObject.from_dict(rule_object_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


