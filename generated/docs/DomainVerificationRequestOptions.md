# DomainVerificationRequestOptions

Options for the verification type. Only `dkim` uses options. Nylas ignores other keys in this object.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**use_2048_bit_key** | **bool** | For &#x60;dkim&#x60;, use a 2048-bit key instead of the default 1024-bit key. | [optional] [default to False]

## Example

```python
from nylas_python_sdk.models.domain_verification_request_options import DomainVerificationRequestOptions

# TODO update the JSON string below
json = "{}"
# create an instance of DomainVerificationRequestOptions from a JSON string
domain_verification_request_options_instance = DomainVerificationRequestOptions.from_json(json)
# print the JSON string representation of the object
print(DomainVerificationRequestOptions.to_json())

# convert the object into a dict
domain_verification_request_options_dict = domain_verification_request_options_instance.to_dict()
# create an instance of DomainVerificationRequestOptions from a dict
domain_verification_request_options_from_dict = DomainVerificationRequestOptions.from_dict(domain_verification_request_options_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


