# MigrationSnapshotBatchCloneRequest


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**limit** | **int** | Number of accounts to migrate. Nylas orders the migration records created by the snapshot job, by &#x60;imported_at&#x60; timestamp from oldest to newest. | [optional] [default to 1000]
**offset** | **int** | Number of accounts to skip. Nylas orders the migration records created by the snapshot job, by &#x60;imported_at&#x60; timestamp from oldest to newest. | [optional] [default to 0]
**providers** | **List[str]** | Use this setting to limit the migration job to a specific provider or providers, so you can migrate one type at a time. If you don&#39;t specify any providers, Nylas migrates all supported providers. | [optional] 
**mode** | **str** | Use this setting to limit the migration job to accounts that have specific statuses, or when retrying failed migrations. - &#39;all&#39;: No filtering, migrate all accounts that meet the request criteria. - &#39;only_new&#39;: Migrate only accounts that haven&#39;t attempted migration. - &#39;only_failed&#39;: Migrate only accounts that attempted migration previously and were marked as failed. | [optional] [default to 'all']

## Example

```python
from nylas_python_sdk.models.migration_snapshot_batch_clone_request import MigrationSnapshotBatchCloneRequest

# TODO update the JSON string below
json = "{}"
# create an instance of MigrationSnapshotBatchCloneRequest from a JSON string
migration_snapshot_batch_clone_request_instance = MigrationSnapshotBatchCloneRequest.from_json(json)
# print the JSON string representation of the object
print(MigrationSnapshotBatchCloneRequest.to_json())

# convert the object into a dict
migration_snapshot_batch_clone_request_dict = migration_snapshot_batch_clone_request_instance.to_dict()
# create an instance of MigrationSnapshotBatchCloneRequest from a dict
migration_snapshot_batch_clone_request_from_dict = MigrationSnapshotBatchCloneRequest.from_dict(migration_snapshot_batch_clone_request_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


