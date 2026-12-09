# DeleteIamPrincipal200Response


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**request_id** | **str** | The ID of the request. | [optional] 

## Example

```python
from nylas_python_sdk.models.delete_iam_principal200_response import DeleteIamPrincipal200Response

# TODO update the JSON string below
json = "{}"
# create an instance of DeleteIamPrincipal200Response from a JSON string
delete_iam_principal200_response_instance = DeleteIamPrincipal200Response.from_json(json)
# print the JSON string representation of the object
print(DeleteIamPrincipal200Response.to_json())

# convert the object into a dict
delete_iam_principal200_response_dict = delete_iam_principal200_response_instance.to_dict()
# create an instance of DeleteIamPrincipal200Response from a dict
delete_iam_principal200_response_from_dict = DeleteIamPrincipal200Response.from_dict(delete_iam_principal200_response_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


