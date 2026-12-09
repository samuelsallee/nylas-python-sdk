# PolicyObjectLimits

Operational limits enforced for inboxes that use this policy. All fields are optional. If omitted, each limit defaults to the plan's maximum allowed value. If a requested value exceeds the plan limit, the API returns an error. `limit_storage_total`, `limit_count_daily_message_received`, `limit_count_daily_email_sent`, `limit_inbox_retention_period`, and `limit_spam_retention_period` use `-1` for unlimited. You can set `-1` only when your plan sets no limit for that field.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**limit_attachment_size_limit** | **int** | Maximum size (in bytes) for a single attachment. | [optional] 
**limit_attachment_count_limit** | **int** | Maximum number of attachments allowed on a single message. | [optional] 
**limit_attachment_allowed_types** | **List[str]** | Allowed attachment MIME types. If empty or omitted, all types permitted by the plan are allowed. | [optional] 
**limit_size_total_mime** | **int** | Maximum total MIME size (in bytes) for a single message, including all attachments. | [optional] 
**limit_storage_total** | **int** | Maximum total storage (in bytes) for each inbox that uses this policy. &#x60;-1&#x60; means unlimited. | [optional] 
**limit_count_daily_message_received** | **int** | Maximum number of messages each grant can receive per day. &#x60;-1&#x60; means unlimited. | [optional] 
**limit_count_daily_email_sent** | **int** | Maximum number of messages each grant can send per day. &#x60;-1&#x60; means unlimited. | [optional] 
**limit_inbox_retention_period** | **int** | How long (in days) to retain messages in the inbox before they are deleted. Must be greater than &#x60;limit_spam_retention_period&#x60; when both are set. &#x60;-1&#x60; means unlimited. | [optional] 
**limit_spam_retention_period** | **int** | How long (in days) to retain messages in the spam folder before they are deleted. Must be shorter than &#x60;limit_inbox_retention_period&#x60; when both are set. &#x60;-1&#x60; means unlimited. | [optional] 

## Example

```python
from nylas_python_sdk.models.policy_object_limits import PolicyObjectLimits

# TODO update the JSON string below
json = "{}"
# create an instance of PolicyObjectLimits from a JSON string
policy_object_limits_instance = PolicyObjectLimits.from_json(json)
# print the JSON string representation of the object
print(PolicyObjectLimits.to_json())

# convert the object into a dict
policy_object_limits_dict = policy_object_limits_instance.to_dict()
# create an instance of PolicyObjectLimits from a dict
policy_object_limits_from_dict = PolicyObjectLimits.from_dict(policy_object_limits_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


