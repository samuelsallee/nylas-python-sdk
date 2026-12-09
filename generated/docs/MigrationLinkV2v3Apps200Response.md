# MigrationLinkV2v3Apps200Response


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**request_id** | **str** | The request ID. | [optional] 
**data** | [**ApplicationObject**](ApplicationObject.md) |  | [optional] 

## Example

```python
from nylas_python_sdk.models.migration_link_v2v3_apps200_response import MigrationLinkV2v3Apps200Response

# TODO update the JSON string below
json = "{}"
# create an instance of MigrationLinkV2v3Apps200Response from a JSON string
migration_link_v2v3_apps200_response_instance = MigrationLinkV2v3Apps200Response.from_json(json)
# print the JSON string representation of the object
print(MigrationLinkV2v3Apps200Response.to_json())

# convert the object into a dict
migration_link_v2v3_apps200_response_dict = migration_link_v2v3_apps200_response_instance.to_dict()
# create an instance of MigrationLinkV2v3Apps200Response from a dict
migration_link_v2v3_apps200_response_from_dict = MigrationLinkV2v3Apps200Response.from_dict(migration_link_v2v3_apps200_response_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


