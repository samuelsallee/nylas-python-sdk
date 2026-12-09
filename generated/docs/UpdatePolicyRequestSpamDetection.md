# UpdatePolicyRequestSpamDetection


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**use_list_dnsbl** | **bool** |  | [optional] 
**use_header_anomaly_detection** | **bool** |  | [optional] 
**spam_sensitivity** | **float** |  | [optional] 

## Example

```python
from nylas_python_sdk.models.update_policy_request_spam_detection import UpdatePolicyRequestSpamDetection

# TODO update the JSON string below
json = "{}"
# create an instance of UpdatePolicyRequestSpamDetection from a JSON string
update_policy_request_spam_detection_instance = UpdatePolicyRequestSpamDetection.from_json(json)
# print the JSON string representation of the object
print(UpdatePolicyRequestSpamDetection.to_json())

# convert the object into a dict
update_policy_request_spam_detection_dict = update_policy_request_spam_detection_instance.to_dict()
# create an instance of UpdatePolicyRequestSpamDetection from a dict
update_policy_request_spam_detection_from_dict = UpdatePolicyRequestSpamDetection.from_dict(update_policy_request_spam_detection_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


