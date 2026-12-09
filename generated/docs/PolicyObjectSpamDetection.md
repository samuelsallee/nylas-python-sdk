# PolicyObjectSpamDetection

Spam detection configuration for inboxes that use this policy.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**use_list_dnsbl** | **bool** | If &#x60;true&#x60;, enables DNS-based block list (DNSBL) checking on inbound messages. | [optional] 
**use_header_anomaly_detection** | **bool** | If &#x60;true&#x60;, enables header anomaly detection on inbound messages. | [optional] 
**spam_sensitivity** | **float** | Spam detection sensitivity. Must be between &#x60;0.1&#x60; and &#x60;5.0&#x60;. Higher values mark more messages as spam. | [optional] [default to 1]

## Example

```python
from nylas_python_sdk.models.policy_object_spam_detection import PolicyObjectSpamDetection

# TODO update the JSON string below
json = "{}"
# create an instance of PolicyObjectSpamDetection from a JSON string
policy_object_spam_detection_instance = PolicyObjectSpamDetection.from_json(json)
# print the JSON string representation of the object
print(PolicyObjectSpamDetection.to_json())

# convert the object into a dict
policy_object_spam_detection_dict = policy_object_spam_detection_instance.to_dict()
# create an instance of PolicyObjectSpamDetection from a dict
policy_object_spam_detection_from_dict = PolicyObjectSpamDetection.from_dict(policy_object_spam_detection_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


