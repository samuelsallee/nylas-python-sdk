# VerifyDomain200Response


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**request_id** | **str** | ID of the request. | [optional] 
**data** | [**DomainVerificationResponse**](DomainVerificationResponse.md) |  | [optional] 

## Example

```python
from nylas_python_sdk.models.verify_domain200_response import VerifyDomain200Response

# TODO update the JSON string below
json = "{}"
# create an instance of VerifyDomain200Response from a JSON string
verify_domain200_response_instance = VerifyDomain200Response.from_json(json)
# print the JSON string representation of the object
print(VerifyDomain200Response.to_json())

# convert the object into a dict
verify_domain200_response_dict = verify_domain200_response_instance.to_dict()
# create an instance of VerifyDomain200Response from a dict
verify_domain200_response_from_dict = VerifyDomain200Response.from_dict(verify_domain200_response_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


