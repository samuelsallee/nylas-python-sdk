# GetIamCredential200Response


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**request_id** | **str** | The ID of the request. | [optional] 
**data** | [**Credential**](Credential.md) |  | [optional] 

## Example

```python
from nylas_python_sdk.models.get_iam_credential200_response import GetIamCredential200Response

# TODO update the JSON string below
json = "{}"
# create an instance of GetIamCredential200Response from a JSON string
get_iam_credential200_response_instance = GetIamCredential200Response.from_json(json)
# print the JSON string representation of the object
print(GetIamCredential200Response.to_json())

# convert the object into a dict
get_iam_credential200_response_dict = get_iam_credential200_response_instance.to_dict()
# create an instance of GetIamCredential200Response from a dict
get_iam_credential200_response_from_dict = GetIamCredential200Response.from_dict(get_iam_credential200_response_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


