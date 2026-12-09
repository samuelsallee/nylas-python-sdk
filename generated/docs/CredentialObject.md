# CredentialObject


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**id** | **str** | Credential ID | 
**name** | **str** | Unique name of this credential | 
**credential_type** | **str** | The type of the credential, for example &#x60;connector&#x60;, &#x60;serviceaccount&#x60;, or &#x60;adminconsent&#x60;. | [optional] 
**hashed_data** | **str** | A hash of the credential data. Nylas returns this field when you get or list credentials. | [optional] 
**created_at** | **int** | Date of creation of the credential | 
**updated_at** | **int** | Initially same as &#x60;created_at&#x60;. Can differ if the credential has been updated. | 

## Example

```python
from nylas_python_sdk.models.credential_object import CredentialObject

# TODO update the JSON string below
json = "{}"
# create an instance of CredentialObject from a JSON string
credential_object_instance = CredentialObject.from_json(json)
# print the JSON string representation of the object
print(CredentialObject.to_json())

# convert the object into a dict
credential_object_dict = credential_object_instance.to_dict()
# create an instance of CredentialObject from a dict
credential_object_from_dict = CredentialObject.from_dict(credential_object_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


