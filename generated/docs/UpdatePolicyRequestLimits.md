# UpdatePolicyRequestLimits

Each value must be within your plan's maximum. `limit_storage_total`, `limit_count_daily_message_received`, `limit_count_daily_email_sent`, `limit_inbox_retention_period`, and `limit_spam_retention_period` accept `-1` for unlimited when your plan sets no limit for that field. If your plan sets a limit, `-1` returns a `400` error.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**limit_attachment_size_limit** | **int** |  | [optional] 
**limit_attachment_count_limit** | **int** |  | [optional] 
**limit_attachment_allowed_types** | **List[str]** |  | [optional] 
**limit_size_total_mime** | **int** |  | [optional] 
**limit_storage_total** | **int** |  | [optional] 
**limit_count_daily_message_received** | **int** |  | [optional] 
**limit_count_daily_email_sent** | **int** |  | [optional] 
**limit_inbox_retention_period** | **int** |  | [optional] 
**limit_spam_retention_period** | **int** |  | [optional] 

## Example

```python
from nylas_python_sdk.models.update_policy_request_limits import UpdatePolicyRequestLimits

# TODO update the JSON string below
json = "{}"
# create an instance of UpdatePolicyRequestLimits from a JSON string
update_policy_request_limits_instance = UpdatePolicyRequestLimits.from_json(json)
# print the JSON string representation of the object
print(UpdatePolicyRequestLimits.to_json())

# convert the object into a dict
update_policy_request_limits_dict = update_policy_request_limits_instance.to_dict()
# create an instance of UpdatePolicyRequestLimits from a dict
update_policy_request_limits_from_dict = UpdatePolicyRequestLimits.from_dict(update_policy_request_limits_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


