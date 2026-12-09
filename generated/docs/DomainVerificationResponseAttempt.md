# DomainVerificationResponseAttempt

Details about the verification attempt.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**type** | **str** | The type of DNS verification. | [optional] 
**options** | [**DomainVerificationResponseAttemptOptions**](DomainVerificationResponseAttemptOptions.md) |  | [optional] 

## Example

```python
from nylas_python_sdk.models.domain_verification_response_attempt import DomainVerificationResponseAttempt

# TODO update the JSON string below
json = "{}"
# create an instance of DomainVerificationResponseAttempt from a JSON string
domain_verification_response_attempt_instance = DomainVerificationResponseAttempt.from_json(json)
# print the JSON string representation of the object
print(DomainVerificationResponseAttempt.to_json())

# convert the object into a dict
domain_verification_response_attempt_dict = domain_verification_response_attempt_instance.to_dict()
# create an instance of DomainVerificationResponseAttempt from a dict
domain_verification_response_attempt_from_dict = DomainVerificationResponseAttempt.from_dict(domain_verification_response_attempt_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


