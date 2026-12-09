# DomainVerificationResponseAttemptOptions

The DNS record to add. Not included for `dmarc` and `arc`.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**host** | **str** | The record&#39;s host, relative to your root domain. &#x60;@&#x60; is the root domain itself. | [optional] 
**type** | **str** | The DNS record type. | [optional] 
**value** | **str** | The DNS record value to set. | [optional] 

## Example

```python
from nylas_python_sdk.models.domain_verification_response_attempt_options import DomainVerificationResponseAttemptOptions

# TODO update the JSON string below
json = "{}"
# create an instance of DomainVerificationResponseAttemptOptions from a JSON string
domain_verification_response_attempt_options_instance = DomainVerificationResponseAttemptOptions.from_json(json)
# print the JSON string representation of the object
print(DomainVerificationResponseAttemptOptions.to_json())

# convert the object into a dict
domain_verification_response_attempt_options_dict = domain_verification_response_attempt_options_instance.to_dict()
# create an instance of DomainVerificationResponseAttemptOptions from a dict
domain_verification_response_attempt_options_from_dict = DomainVerificationResponseAttemptOptions.from_dict(domain_verification_response_attempt_options_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


