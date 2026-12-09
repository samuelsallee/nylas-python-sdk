# DomainVerificationRequest


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**type** | **str** | The verification type. Nylas doesn&#39;t check &#x60;dmarc&#x60; or &#x60;arc&#x60; records. | 
**options** | [**DomainVerificationRequestOptions**](DomainVerificationRequestOptions.md) |  | [optional] 

## Example

```python
from nylas_python_sdk.models.domain_verification_request import DomainVerificationRequest

# TODO update the JSON string below
json = "{}"
# create an instance of DomainVerificationRequest from a JSON string
domain_verification_request_instance = DomainVerificationRequest.from_json(json)
# print the JSON string representation of the object
print(DomainVerificationRequest.to_json())

# convert the object into a dict
domain_verification_request_dict = domain_verification_request_instance.to_dict()
# create an instance of DomainVerificationRequest from a dict
domain_verification_request_from_dict = DomainVerificationRequest.from_dict(domain_verification_request_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


