# CreatePolicyRequestSpamDetection


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**use_list_dnsbl** | **bool** |  | [optional] 
**use_header_anomaly_detection** | **bool** |  | [optional] 
**spam_sensitivity** | **float** |  | [optional] 

## Example

```python
from nylas_python_sdk.models.create_policy_request_spam_detection import CreatePolicyRequestSpamDetection

# TODO update the JSON string below
json = "{}"
# create an instance of CreatePolicyRequestSpamDetection from a JSON string
create_policy_request_spam_detection_instance = CreatePolicyRequestSpamDetection.from_json(json)
# print the JSON string representation of the object
print(CreatePolicyRequestSpamDetection.to_json())

# convert the object into a dict
create_policy_request_spam_detection_dict = create_policy_request_spam_detection_instance.to_dict()
# create an instance of CreatePolicyRequestSpamDetection from a dict
create_policy_request_spam_detection_from_dict = CreatePolicyRequestSpamDetection.from_dict(create_policy_request_spam_detection_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


