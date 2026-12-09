# PutSignatureRequest

Include `name`, `body`, or both.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**name** | **str** | Updated label for the signature. | [optional] 
**body** | **str** | Updated HTML content for the signature. Maximum 100 KB. Nylas stores the HTML as you send it. | [optional] 

## Example

```python
from nylas_python_sdk.models.put_signature_request import PutSignatureRequest

# TODO update the JSON string below
json = "{}"
# create an instance of PutSignatureRequest from a JSON string
put_signature_request_instance = PutSignatureRequest.from_json(json)
# print the JSON string representation of the object
print(PutSignatureRequest.to_json())

# convert the object into a dict
put_signature_request_dict = put_signature_request_instance.to_dict()
# create an instance of PutSignatureRequest from a dict
put_signature_request_from_dict = PutSignatureRequest.from_dict(put_signature_request_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


