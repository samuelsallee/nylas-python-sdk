# MigrationSnapshotBatchClone200ResponseData


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**clone_job** | [**MigrationJob**](MigrationJob.md) |  | [optional] 
**snapshot_job** | [**MigrationJob**](MigrationJob.md) |  | [optional] 

## Example

```python
from nylas_python_sdk.models.migration_snapshot_batch_clone200_response_data import MigrationSnapshotBatchClone200ResponseData

# TODO update the JSON string below
json = "{}"
# create an instance of MigrationSnapshotBatchClone200ResponseData from a JSON string
migration_snapshot_batch_clone200_response_data_instance = MigrationSnapshotBatchClone200ResponseData.from_json(json)
# print the JSON string representation of the object
print(MigrationSnapshotBatchClone200ResponseData.to_json())

# convert the object into a dict
migration_snapshot_batch_clone200_response_data_dict = migration_snapshot_batch_clone200_response_data_instance.to_dict()
# create an instance of MigrationSnapshotBatchClone200ResponseData from a dict
migration_snapshot_batch_clone200_response_data_from_dict = MigrationSnapshotBatchClone200ResponseData.from_dict(migration_snapshot_batch_clone200_response_data_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


