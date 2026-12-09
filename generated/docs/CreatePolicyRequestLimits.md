# CreatePolicyRequestLimits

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
**limit_inbox_retention_period** | **int** | Days. Must be greater than &#x60;limit_spam_retention_period&#x60; when both are set. | [optional] 
**limit_spam_retention_period** | **int** | Days. Must be shorter than &#x60;limit_inbox_retention_period&#x60; when both are set. | [optional] 

## Example

```python
from nylas_python_sdk.models.create_policy_request_limits import CreatePolicyRequestLimits

# TODO update the JSON string below
json = "{}"
# create an instance of CreatePolicyRequestLimits from a JSON string
create_policy_request_limits_instance = CreatePolicyRequestLimits.from_json(json)
# print the JSON string representation of the object
print(CreatePolicyRequestLimits.to_json())

# convert the object into a dict
create_policy_request_limits_dict = create_policy_request_limits_instance.to_dict()
# create an instance of CreatePolicyRequestLimits from a dict
create_policy_request_limits_from_dict = CreatePolicyRequestLimits.from_dict(create_policy_request_limits_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


