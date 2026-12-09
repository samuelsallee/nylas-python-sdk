# CreatedCredential


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**id** | **str** | The API key&#39;s ID. | 
**principal_id** | **str** | The ID of the principal the API key belongs to. | 
**type** | **str** | The credential type. | 
**name** | **str** | A name for the API key, such as the service that uses it. Nylas trims leading and trailing spaces. | 
**status** | **str** | Whether the API key can authenticate. | 
**expires_at** | **int** | When the API key expires, as a Unix timestamp in seconds. Every new API key has an expiration. | 
**created_at** | **int** | When the API key was created, as a Unix timestamp in seconds. | 
**updated_at** | **int** | When the API key was last updated, as a Unix timestamp in seconds. | 
**secret** | **str** | The API key. Nylas only returns it once, when you create the key. Store it securely and don&#39;t log this response. | 

## Example

```python
from nylas_python_sdk.models.created_credential import CreatedCredential

# TODO update the JSON string below
json = "{}"
# create an instance of CreatedCredential from a JSON string
created_credential_instance = CreatedCredential.from_json(json)
# print the JSON string representation of the object
print(CreatedCredential.to_json())

# convert the object into a dict
created_credential_dict = created_credential_instance.to_dict()
# create an instance of CreatedCredential from a dict
created_credential_from_dict = CreatedCredential.from_dict(created_credential_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


