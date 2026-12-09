# MigrationImportV2App200Response


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**request_id** | **str** | The request ID. | [optional] 
**data** | **str** | Info message about success. | [optional] 

## Example

```python
from nylas_python_sdk.models.migration_import_v2_app200_response import MigrationImportV2App200Response

# TODO update the JSON string below
json = "{}"
# create an instance of MigrationImportV2App200Response from a JSON string
migration_import_v2_app200_response_instance = MigrationImportV2App200Response.from_json(json)
# print the JSON string representation of the object
print(MigrationImportV2App200Response.to_json())

# convert the object into a dict
migration_import_v2_app200_response_dict = migration_import_v2_app200_response_instance.to_dict()
# create an instance of MigrationImportV2App200Response from a dict
migration_import_v2_app200_response_from_dict = MigrationImportV2App200Response.from_dict(migration_import_v2_app200_response_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


