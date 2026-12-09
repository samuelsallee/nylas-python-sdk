# DomainVerificationResponse


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**domain_id** | **str** | The ID of the domain. | [optional] 
**attempt** | [**DomainVerificationResponseAttempt**](DomainVerificationResponseAttempt.md) |  | [optional] 
**status** | **str** | The status of the verification attempt. | [optional] 
**created_at** | **float** | When the verification attempt was created, as a Unix timestamp in seconds. | [optional] 
**expires_at** | **float** | When the record values expire, as a Unix timestamp in seconds. Values expire 2 days after Nylas generates them. Not included once the type is verified. | [optional] 
**message** | **str** | A human-readable message about the verification status. | [optional] 

## Example

```python
from nylas_python_sdk.models.domain_verification_response import DomainVerificationResponse

# TODO update the JSON string below
json = "{}"
# create an instance of DomainVerificationResponse from a JSON string
domain_verification_response_instance = DomainVerificationResponse.from_json(json)
# print the JSON string representation of the object
print(DomainVerificationResponse.to_json())

# convert the object into a dict
domain_verification_response_dict = domain_verification_response_instance.to_dict()
# create an instance of DomainVerificationResponse from a dict
domain_verification_response_from_dict = DomainVerificationResponse.from_dict(domain_verification_response_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


