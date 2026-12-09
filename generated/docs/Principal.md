# Principal


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**id** | **str** | The principal&#39;s ID. | 
**organization_id** | **str** | Your organization&#39;s ID. Nylas sets it from the API key you authenticate with. | 
**name** | **str** | A name for the principal, such as the service that uses it. Nylas trims leading and trailing spaces. | 
**description** | **str** | A description of what the principal is for. | [default to '']
**status** | **str** | Whether the principal&#39;s API keys can authenticate. | [default to 'active']
**roles** | **List[str]** | Up to 100 system or custom role IDs. Nylas removes duplicates. Manage custom roles in the Dashboard. | 
**direct_permissions** | **List[str]** | Up to 100 permission IDs assigned directly to the principal. Nylas removes duplicates. See the [permissions reference](/docs/v3/auth/nylas-iam/permissions/). | 
**resource_binding** | [**ResourceBinding**](ResourceBinding.md) | The principal&#39;s resource binding. It&#39;s &#x60;null&#x60; if the bound resource was deleted. | 
**created_at** | **int** | When the principal was created, as a Unix timestamp in seconds. | 
**updated_at** | **int** | When the principal was last updated, as a Unix timestamp in seconds. | 

## Example

```python
from nylas_python_sdk.models.principal import Principal

# TODO update the JSON string below
json = "{}"
# create an instance of Principal from a JSON string
principal_instance = Principal.from_json(json)
# print the JSON string representation of the object
print(Principal.to_json())

# convert the object into a dict
principal_dict = principal_instance.to_dict()
# create an instance of Principal from a dict
principal_from_dict = Principal.from_dict(principal_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


