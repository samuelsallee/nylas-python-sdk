# PolicyObject


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**id** | **str** | Globally unique identifier for the policy (UUID). | [optional] 
**name** | **str** | A human-readable name for the policy. 1–256 characters. Required on create. | [optional] 
**application_id** | **str** | The ID of the application that owns the policy. Read-only; derived from the authenticated API key. | [optional] 
**organization_id** | **str** | The ID of the Nylas organization that owns the policy. Read-only; derived from the authenticated API key. | [optional] 
**limits** | [**PolicyObjectLimits**](PolicyObjectLimits.md) |  | [optional] 
**rules** | **List[str]** | (Legacy) Rule IDs linked to this policy. Rule evaluation uses the &#x60;rule_ids&#x60; array on the [workspace](/docs/reference/api/workspaces/), not the policy. Set rules on the workspace instead. Whether rules are allowed depends on your plan. | [optional] 
**spam_detection** | [**PolicyObjectSpamDetection**](PolicyObjectSpamDetection.md) |  | [optional] 
**created_at** | **int** | When the policy was created, in seconds using the Unix timestamp format. | [optional] 
**updated_at** | **int** | When the policy was last updated, in seconds using the Unix timestamp format. | [optional] 

## Example

```python
from nylas_python_sdk.models.policy_object import PolicyObject

# TODO update the JSON string below
json = "{}"
# create an instance of PolicyObject from a JSON string
policy_object_instance = PolicyObject.from_json(json)
# print the JSON string representation of the object
print(PolicyObject.to_json())

# convert the object into a dict
policy_object_dict = policy_object_instance.to_dict()
# create an instance of PolicyObject from a dict
policy_object_from_dict = PolicyObject.from_dict(policy_object_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


