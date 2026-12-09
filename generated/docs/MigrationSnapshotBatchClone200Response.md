# MigrationSnapshotBatchClone200Response


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**request_id** | **str** | The request ID. | [optional] 
**data** | [**MigrationSnapshotBatchClone200ResponseData**](MigrationSnapshotBatchClone200ResponseData.md) |  | [optional] 

## Example

```python
from nylas_python_sdk.models.migration_snapshot_batch_clone200_response import MigrationSnapshotBatchClone200Response

# TODO update the JSON string below
json = "{}"
# create an instance of MigrationSnapshotBatchClone200Response from a JSON string
migration_snapshot_batch_clone200_response_instance = MigrationSnapshotBatchClone200Response.from_json(json)
# print the JSON string representation of the object
print(MigrationSnapshotBatchClone200Response.to_json())

# convert the object into a dict
migration_snapshot_batch_clone200_response_dict = migration_snapshot_batch_clone200_response_instance.to_dict()
# create an instance of MigrationSnapshotBatchClone200Response from a dict
migration_snapshot_batch_clone200_response_from_dict = MigrationSnapshotBatchClone200Response.from_dict(migration_snapshot_batch_clone200_response_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


