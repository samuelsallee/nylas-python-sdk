# PrincipalUpdate


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**name** | **str** | A name for the principal, such as the service that uses it. Nylas trims leading and trailing spaces. | [optional] 
**description** | **str** | A description of what the principal is for. | [optional] 
**status** | **str** | Whether the principal&#39;s API keys can authenticate. | [optional] 
**roles** | **List[str]** | Up to 100 system or custom role IDs. Nylas removes duplicates. Manage custom roles in the Dashboard. | [optional] 
**direct_permissions** | **List[str]** | Up to 100 permission IDs assigned directly to the principal. Nylas removes duplicates. See the [permissions reference](/docs/v3/auth/nylas-iam/permissions/). | [optional] 
**resource_binding** | [**ResourceBinding**](ResourceBinding.md) |  | [optional] 

## Example

```python
from nylas_python_sdk.models.principal_update import PrincipalUpdate

# TODO update the JSON string below
json = "{}"
# create an instance of PrincipalUpdate from a JSON string
principal_update_instance = PrincipalUpdate.from_json(json)
# print the JSON string representation of the object
print(PrincipalUpdate.to_json())

# convert the object into a dict
principal_update_dict = principal_update_instance.to_dict()
# create an instance of PrincipalUpdate from a dict
principal_update_from_dict = PrincipalUpdate.from_dict(principal_update_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


