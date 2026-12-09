# Signature


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**id** | **UUID** | Globally unique identifier for the signature. | [readonly] 
**name** | **str** | A label for the signature (for example, \&quot;Work\&quot;, \&quot;Personal\&quot;, or \&quot;Mobile\&quot;). | 
**body** | **str** | The HTML content of the signature. | 
**created_at** | **int** | Unix timestamp when the signature was created. | [readonly] 
**updated_at** | **int** | Unix timestamp when the signature was last modified. | [readonly] 

## Example

```python
from nylas_python_sdk.models.signature import Signature

# TODO update the JSON string below
json = "{}"
# create an instance of Signature from a JSON string
signature_instance = Signature.from_json(json)
# print the JSON string representation of the object
print(Signature.to_json())

# convert the object into a dict
signature_dict = signature_instance.to_dict()
# create an instance of Signature from a dict
signature_from_dict = Signature.from_dict(signature_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


