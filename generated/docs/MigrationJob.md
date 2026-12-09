# MigrationJob


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**job_id** | **str** | An identifier for the migration job. | 
**type** | **str** | The type of job. | 
**public_application_id** | **str** | The ID of v3 application this job is running for. | 
**status** | **str** | The state of the job.  - **Pending**: The job has been created, but not started. Batch clone runs only after the linked snapshot job is completed. - **Running**: The job is currently running. - **Completed**: The job has successfully finished all migrations. - **Failed**: _All_ migrations failed. - **Partial**: The job successfully migrated _some_ accounts, but some could not be migrated or were created as \&quot;placeholder\&quot; grants. | 
**count_all** | **int** | A total number of accounts to be migrated. The total is a sum of the successful and failed migrations. | 
**count_success** | **int** | The number of accounts that were successfully migrated. | 
**count_failed** | **int** | The number of accounts that were unable to migrate. | 
**count_warning** | **int** | The number of accounts that were migrated as invalid grants (\&quot;placeholder\&quot; grant ready for re-authentication). | 
**created_at** | **int** | The time when the job was created, in seconds using the Unix timestamp format. | 
**updated_at** | **int** | The time the job was updated, in seconds using the Unix timestamp format. | 
**linked_job_id** | **str** | The bulk migration tool creates two separate jobs that run one after the other. This ID links them together. | [optional] 

## Example

```python
from nylas_python_sdk.models.migration_job import MigrationJob

# TODO update the JSON string below
json = "{}"
# create an instance of MigrationJob from a JSON string
migration_job_instance = MigrationJob.from_json(json)
# print the JSON string representation of the object
print(MigrationJob.to_json())

# convert the object into a dict
migration_job_dict = migration_job_instance.to_dict()
# create an instance of MigrationJob from a dict
migration_job_from_dict = MigrationJob.from_dict(migration_job_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


