# PrincipalCreate


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**name** | **str** | A name for the principal, such as the service that uses it. Nylas trims leading and trailing spaces. | 
**description** | **str** | A description of what the principal is for. | [optional] [default to '']
**status** | **str** | Whether the principal&#39;s API keys can authenticate. | [optional] [default to 'active']
**roles** | **List[str]** | Up to 100 system or custom role IDs. Nylas removes duplicates. Manage custom roles in the Dashboard. | [optional] 
**direct_permissions** | **List[str]** | Up to 100 permission IDs assigned directly to the principal. Nylas removes duplicates. See the [permissions reference](/docs/v3/auth/nylas-iam/permissions/). | [optional] 
**resource_binding** | [**ResourceBinding**](ResourceBinding.md) |  | 

## Example

```python
from nylas_python_sdk.models.principal_create import PrincipalCreate

# TODO update the JSON string below
json = "{}"
# create an instance of PrincipalCreate from a JSON string
principal_create_instance = PrincipalCreate.from_json(json)
# print the JSON string representation of the object
print(PrincipalCreate.to_json())

# convert the object into a dict
principal_create_dict = principal_create_instance.to_dict()
# create an instance of PrincipalCreate from a dict
principal_create_from_dict = PrincipalCreate.from_dict(principal_create_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


