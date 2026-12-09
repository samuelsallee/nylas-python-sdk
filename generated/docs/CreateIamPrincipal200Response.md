# CreateIamPrincipal200Response


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**request_id** | **str** | The ID of the request. | [optional] 
**data** | [**Principal**](Principal.md) |  | [optional] 

## Example

```python
from nylas_python_sdk.models.create_iam_principal200_response import CreateIamPrincipal200Response

# TODO update the JSON string below
json = "{}"
# create an instance of CreateIamPrincipal200Response from a JSON string
create_iam_principal200_response_instance = CreateIamPrincipal200Response.from_json(json)
# print the JSON string representation of the object
print(CreateIamPrincipal200Response.to_json())

# convert the object into a dict
create_iam_principal200_response_dict = create_iam_principal200_response_instance.to_dict()
# create an instance of CreateIamPrincipal200Response from a dict
create_iam_principal200_response_from_dict = CreateIamPrincipal200Response.from_dict(create_iam_principal200_response_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


