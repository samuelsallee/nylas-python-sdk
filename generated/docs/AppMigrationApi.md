# nylas_python_sdk.AppMigrationApi

All URIs are relative to *https://api.us.nylas.com*

Method | HTTP request | Description
------------- | ------------- | -------------
[**migration_clone_single_account**](AppMigrationApi.md#migration_clone_single_account) | **POST** /v3/migration-tools/grants/{account_id}/clone | Migrate v2 account to v3 grant
[**migration_get_jobs**](AppMigrationApi.md#migration_get_jobs) | **GET** /v3/migration-tools/jobs | Get migration jobs
[**migration_import_v2_app**](AppMigrationApi.md#migration_import_v2_app) | **POST** /v3/migration-tools/import-v2-app | Import v2 app settings to linked v3 app
[**migration_link_v2v3_apps**](AppMigrationApi.md#migration_link_v2v3_apps) | **POST** /v3/migration-tools/link-v2v3-apps | Link a v2 app to a v3 app
[**migration_snapshot_batch_clone**](AppMigrationApi.md#migration_snapshot_batch_clone) | **POST** /v3/migration-tools/snapshot-batch-clone | Batch clone v2 accounts to v3 grants


# **migration_clone_single_account**
> ByoAuth201Response migration_clone_single_account(account_id, allow_invalid_grant_creation=allow_invalid_grant_creation, clone_exchange=clone_exchange)

**Synchronous variant:** `migration_clone_single_account_sync(...)` — same parameters and return type, but blocks until completion instead of requiring `await`.

Migrate v2 account to v3 grant

Migrates a single v2 connected account to a v3 grant. Use this endpoint to migrate a few accounts
to v3 as a test, then use the
[Batch Clone endpoint](/docs/reference/api/app-migration/migration_snapshot_batch_clone/)
to migrate the rest.

Before you use this endpoint, your v2 Nylas applications need to be linked to their corresponding v3
applications and you need to have a working equivalent
[authentication connector](/docs/reference/api/connectors-integrations/) for each provider
you use. If you need help with this process, [learn how to get support](/docs/support/).

During migration, Nylas maps the v2 provider to its v3 equivalent using the connected account's
v2 authorization type and provider. All sensitive data (such as tokens and passwords) is encrypted
and securely transfered only within the Nylas infrastructure. No secrets exit the internal Nylas
network.

This endpoint is rate limited to 20 requests per second, per Nylas application ID.

### Create placeholder grants

Nylas can migrate existing Microsoft Graph, Office 365, and EWS accounts that use token
authentication. It can't fully migrate
[some types of Microsoft accounts](/docs/v2/upgrade-to-v3/upgrade/migrating-microsoft-accounts/#microsoft-account-import-compatibility-in-v3)
because of provider limitations and scope changes in v3.

By default, Nylas creates an invalid v3 Grant with fake credentials for accounts that it can't
automatically migrate. These grants act as "placeholders" that the user can manually authenticate
to later. You can turn this feature off for Microsoft accounts only by setting the `clone_exchange`
query parameter to `false`, or for all providers by setting `allow_invalid_grant_creation` to
`false`.

### Example

* Bearer (NYLAS_API_KEY) Authentication (NYLAS_API_KEY):

```python
import nylas_python_sdk
from nylas_python_sdk.models.byo_auth201_response import ByoAuth201Response
from nylas_python_sdk.rest import ApiException
from pprint import pprint

# Defining the host is optional and defaults to https://api.us.nylas.com
# See configuration.py for a list of all supported configuration parameters.
configuration = nylas_python_sdk.Configuration(
    host = "https://api.us.nylas.com"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure Bearer authorization (NYLAS_API_KEY): NYLAS_API_KEY
configuration = nylas_python_sdk.Configuration(
    access_token = os.environ["BEARER_TOKEN"]
)

# Enter a context with an instance of the API client
async with nylas_python_sdk.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = nylas_python_sdk.AppMigrationApi(api_client)
    account_id = 'df0yq6c9okc6t9j4ejd5nyrt7' # str | 
    allow_invalid_grant_creation = True # bool | (Not supported for Microsoft) When `true`, Nylas creates invalid v3 grants with fake credentials for all connected accounts in your request. These grants act as placeholders that users can authenticate to later. (optional) (default to True)
    clone_exchange = True # bool | (Microsoft only) When `true`, Nylas creates invalid v3 grants with fake credentials for any Microsoft accounts that can't be automatically migrated. These grants act as placeholders that users can authenticate to later. (optional) (default to True)

    try:
        # Migrate v2 account to v3 grant
        api_response = await api_instance.migration_clone_single_account(account_id, allow_invalid_grant_creation=allow_invalid_grant_creation, clone_exchange=clone_exchange)
        print("The response of AppMigrationApi->migration_clone_single_account:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling AppMigrationApi->migration_clone_single_account: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **account_id** | **str**|  | 
 **allow_invalid_grant_creation** | **bool**| (Not supported for Microsoft) When &#x60;true&#x60;, Nylas creates invalid v3 grants with fake credentials for all connected accounts in your request. These grants act as placeholders that users can authenticate to later. | [optional] [default to True]
 **clone_exchange** | **bool**| (Microsoft only) When &#x60;true&#x60;, Nylas creates invalid v3 grants with fake credentials for any Microsoft accounts that can&#39;t be automatically migrated. These grants act as placeholders that users can authenticate to later. | [optional] [default to True]

### Return type

[**ByoAuth201Response**](ByoAuth201Response.md)

### Authorization

[NYLAS_API_KEY](../README.md#NYLAS_API_KEY)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | On success, returns the v3 Grant object Nylas created as part of the migration. |  -  |
**400** | Bad Request |  -  |
**401** | Not Authenticated |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **migration_get_jobs**
> MigrationGetJobs200Response migration_get_jobs(status=status, type=type, sort_by_completion=sort_by_completion)

**Synchronous variant:** `migration_get_jobs_sync(...)` — same parameters and return type, but blocks until completion instead of requiring `await`.

Get migration jobs

Get information about the migration jobs for your application, including progress and status, for currently running and finished jobs.

Migration Jobs are a background task. After you start one Nylas returns a success response, and the jobs run in the background until they finish. These jobs do not block other API calls, but also do not send a notification when complete. This API allows you to get general information about a them, so you can see their status. 

There are two types of migration job: "snapshot" and "migration". A Snapshot job takes a snapshot of the application's v2 account data, and prepares it for migration. A Migration job actually turns the v2 account data into v3 grants.

Jobs have a status, which can be one of the following:
- A _pending_ job is queued and waiting to start.
- A _running_ job is currently in progress.
- A _partial_ job has finished, but was not able to migrate all accounts successfully.
- A _completed_ job has finished and successfully migrated _all_ accounts.
- A _failed_ job has finished but did not migrate any accounts.

You can optionally filter the list of jobs to return only jobs with a specific status or type.

You can also use the `sort_by_completion` argument to return the list of jobs with pending and running jobs first, followed by failed, completed, and partial jobs. Finished jobs are ordered by their completion timestamp (`CompletedAt`) from the most recent to the oldest.

If you don't include any query parameters to filter the results, Nylas returns all jobs.

The API is rate limited to 20 requests per second per Nylas application ID.

### Example

* Bearer (NYLAS_API_KEY) Authentication (NYLAS_API_KEY):

```python
import nylas_python_sdk
from nylas_python_sdk.models.migration_get_jobs200_response import MigrationGetJobs200Response
from nylas_python_sdk.rest import ApiException
from pprint import pprint

# Defining the host is optional and defaults to https://api.us.nylas.com
# See configuration.py for a list of all supported configuration parameters.
configuration = nylas_python_sdk.Configuration(
    host = "https://api.us.nylas.com"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure Bearer authorization (NYLAS_API_KEY): NYLAS_API_KEY
configuration = nylas_python_sdk.Configuration(
    access_token = os.environ["BEARER_TOKEN"]
)

# Enter a context with an instance of the API client
async with nylas_python_sdk.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = nylas_python_sdk.AppMigrationApi(api_client)
    status = ['[\"running\",\"completed\"]'] # List[str] | Filter for jobs by status:    - `completed`: The job finished and all accounts were migrated successfully.   - `failed`: The job finished, but no accounts were migrated.   - `partial`: The job finished. Some accounts were migrated successfully, and some failed.   - `pending`: The job is queued.   - `running`: The job is running. (optional)
    type = ['[\"migration\"]'] # List[str] | Filter for jobs by type. (optional)
    sort_by_completion = True # bool | When `true`, Nylas sorts the jobs it returns in the following order:    1. Jobs with `pending` status.   2. Jobs with `running` status.   3. Jobs with all other statuses, from most to least recent `CompletedAt` time. (optional)

    try:
        # Get migration jobs
        api_response = await api_instance.migration_get_jobs(status=status, type=type, sort_by_completion=sort_by_completion)
        print("The response of AppMigrationApi->migration_get_jobs:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling AppMigrationApi->migration_get_jobs: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **status** | [**List[str]**](str.md)| Filter for jobs by status:    - &#x60;completed&#x60;: The job finished and all accounts were migrated successfully.   - &#x60;failed&#x60;: The job finished, but no accounts were migrated.   - &#x60;partial&#x60;: The job finished. Some accounts were migrated successfully, and some failed.   - &#x60;pending&#x60;: The job is queued.   - &#x60;running&#x60;: The job is running. | [optional] 
 **type** | [**List[str]**](str.md)| Filter for jobs by type. | [optional] 
 **sort_by_completion** | **bool**| When &#x60;true&#x60;, Nylas sorts the jobs it returns in the following order:    1. Jobs with &#x60;pending&#x60; status.   2. Jobs with &#x60;running&#x60; status.   3. Jobs with all other statuses, from most to least recent &#x60;CompletedAt&#x60; time. | [optional] 

### Return type

[**MigrationGetJobs200Response**](MigrationGetJobs200Response.md)

### Authorization

[NYLAS_API_KEY](../README.md#NYLAS_API_KEY)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | Returns a list of jobs. |  -  |
**400** | Bad Request |  -  |
**401** | Not Authenticated |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **migration_import_v2_app**
> MigrationImportV2App200Response migration_import_v2_app()

**Synchronous variant:** `migration_import_v2_app_sync(...)` — same parameters and return type, but blocks until completion instead of requiring `await`.

Import v2 app settings to linked v3 app

Import the settings from a v2 Nylas application to its linked v3 application. Before you use this
endpoint, make sure you
[link a v2 application to a v3 application](/docs/reference/api/app-migration/migration_link_v2v3_apps/).

This endpoint imports the following v2 settings, and sets them to the corresponding v3 application
settings:

  - Your website URL.
  - Your icon URL (used to customize the Hosted OAuth page).
  - Redirect URIs for OAuth.
  - Integrations and their settings.
    - Nylas migrates Google integrations to equivalent v3 connectors.
    - If you have v2 Microsoft integrations, you should create a new Azure auth app and update the
    connector settings. For detailed instructions, see
    [Migrating Microsoft accounts](/docs/v2/upgrade-to-v3/upgrade/migrating-microsoft-accounts/).
    - Nylas migrates IMAP, iCloud, and EWS integrations to v3 connectors with auto-generated default
    values.

Nylas automatically detects your application ID from the API key and finds its linked v2
application to begin the import process.

This endpoint is rate limited to 20 requests per second, per Nylas application ID.

### Example

* Bearer (NYLAS_API_KEY) Authentication (NYLAS_API_KEY):

```python
import nylas_python_sdk
from nylas_python_sdk.models.migration_import_v2_app200_response import MigrationImportV2App200Response
from nylas_python_sdk.rest import ApiException
from pprint import pprint

# Defining the host is optional and defaults to https://api.us.nylas.com
# See configuration.py for a list of all supported configuration parameters.
configuration = nylas_python_sdk.Configuration(
    host = "https://api.us.nylas.com"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure Bearer authorization (NYLAS_API_KEY): NYLAS_API_KEY
configuration = nylas_python_sdk.Configuration(
    access_token = os.environ["BEARER_TOKEN"]
)

# Enter a context with an instance of the API client
async with nylas_python_sdk.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = nylas_python_sdk.AppMigrationApi(api_client)

    try:
        # Import v2 app settings to linked v3 app
        api_response = await api_instance.migration_import_v2_app()
        print("The response of AppMigrationApi->migration_import_v2_app:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling AppMigrationApi->migration_import_v2_app: %s\n" % e)
```



### Parameters

This endpoint does not need any parameter.

### Return type

[**MigrationImportV2App200Response**](MigrationImportV2App200Response.md)

### Authorization

[NYLAS_API_KEY](../README.md#NYLAS_API_KEY)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | Immedieately returns a list of two Jobs, Snapshot and BatchClone. Those Jobs continue to synchronously run in the background. |  -  |
**400** | Bad Request |  -  |
**401** | Not Authenticated |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **migration_link_v2v3_apps**
> MigrationLinkV2v3Apps200Response migration_link_v2v3_apps()

**Synchronous variant:** `migration_link_v2v3_apps_sync(...)` — same parameters and return type, but blocks until completion instead of requiring `await`.

Link a v2 app to a v3 app

Link an existing v2 application to an existing v3 application.

<div id="admonition-warning">⚠️<strong>Your v2 and v3 applications must be in the same data center region to use these tools. </strong> You can only use these tools to migrate a v2 application to a v3 application in the same region. You cannot use these to move a v2 application to a different region.</div>

This is the first step of the migration process, and is how you tell Nylas which v2 application you are migrating.

To use this API you need the v2 source application ID and secret, in the format you use to authorize v2 API calls, and the v3 API key from the v3 destination application.

To verify that you own the v2 source application you're linking, add the `BasicV2` API header. This extra header is required. The `BasicV2` API header contains a Base64-encoded `V2_APP_ID:V2_APP_SECRET`, which is also used for Basic auth for any v2 API call.

```bash
--header 'BasicV2: <base64-encoded V2_APP_ID:V2_APP_SECRET> // Use the -n flag when you Base64 encode
```

No further request body is required. Nylas detects the v3 application ID from the API key, and the v2 application ID from the BasicV2 header.

The API is rate limited to 20 requests per second per Nylas application ID.

### Example

* Bearer (NYLAS_API_KEY) Authentication (NYLAS_API_KEY):

```python
import nylas_python_sdk
from nylas_python_sdk.models.migration_link_v2v3_apps200_response import MigrationLinkV2v3Apps200Response
from nylas_python_sdk.rest import ApiException
from pprint import pprint

# Defining the host is optional and defaults to https://api.us.nylas.com
# See configuration.py for a list of all supported configuration parameters.
configuration = nylas_python_sdk.Configuration(
    host = "https://api.us.nylas.com"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure Bearer authorization (NYLAS_API_KEY): NYLAS_API_KEY
configuration = nylas_python_sdk.Configuration(
    access_token = os.environ["BEARER_TOKEN"]
)

# Enter a context with an instance of the API client
async with nylas_python_sdk.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = nylas_python_sdk.AppMigrationApi(api_client)

    try:
        # Link a v2 app to a v3 app
        api_response = await api_instance.migration_link_v2v3_apps()
        print("The response of AppMigrationApi->migration_link_v2v3_apps:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling AppMigrationApi->migration_link_v2v3_apps: %s\n" % e)
```



### Parameters

This endpoint does not need any parameter.

### Return type

[**MigrationLinkV2v3Apps200Response**](MigrationLinkV2v3Apps200Response.md)

### Authorization

[NYLAS_API_KEY](../README.md#NYLAS_API_KEY)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | On success, returns the existing v3 application object with added linked v2 application ID. |  -  |
**400** | Bad Request |  -  |
**401** | Not Authenticated |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **migration_snapshot_batch_clone**
> MigrationSnapshotBatchClone200Response migration_snapshot_batch_clone(allow_invalid_grant_creation=allow_invalid_grant_creation, clone_exchange=clone_exchange, migration_snapshot_batch_clone_request=migration_snapshot_batch_clone_request)

**Synchronous variant:** `migration_snapshot_batch_clone_sync(...)` — same parameters and return type, but blocks until completion instead of requiring `await`.

Batch clone v2 accounts to v3 grants

Starts a batch migration job to clone v2 connected accounts to v3 grants.

Before you use this endpoint, your v2 Nylas applications need to be linked to their corresponding v3
applications and you need to have a working equivalent 
[authentication connector](/docs/reference/api/connectors-integrations/) for each provider
you use. If you need help with this process, [learn how to get support](/docs/support/).

When you make a batch clone request, Nylas starts two background jobs:

  - A snapshot job that prepares non-sensitive v2 account data for migration.
  - A batch clone job that migrates the v2 account data to v3 grants.

Nylas handles all data and logic for these jobs and runs them in the background to they don't block
API responses.

You can filter for certain types of accounts by specifying properties in the body of your request.
Use these options when you want to try migrating certain types of accounts in smaller batches,
or to retry failed migrations. If you don't specify any filters, Nylas uses the default values.

During migration, Nylas maps the v2 provider to its v3 equivalent using the connected account's
v2 authorization type and provider. All sensitive data (such as tokens and passwords) is encrypted
and securely transfered only within the Nylas infrastructure. No secrets exit the internal Nylas
network.

This endpoint is rate limited to 20 requests per second, per Nylas application ID.

### Create placeholder grants

Nylas can migrate existing Microsoft Graph, Office 365, and EWS accounts that use token
authentication. It can't fully migrate
[some types of Microsoft accounts](/docs/v2/upgrade-to-v3/upgrade/migrating-microsoft-accounts/#microsoft-account-import-compatibility-in-v3)
because of provider limitations and scope changes in v3.

By default, Nylas creates an invalid v3 Grant with fake credentials for accounts that it can't
automatically migrate. These grants act as "placeholders" that the user can manually authenticate
to later. You can turn this feature off for Microsoft accounts only by setting the `clone_exchange`
query parameter to `false`, or for all providers by setting `allow_invalid_grant_creation` to
`false`.

### Example

* Bearer (NYLAS_API_KEY) Authentication (NYLAS_API_KEY):

```python
import nylas_python_sdk
from nylas_python_sdk.models.migration_snapshot_batch_clone200_response import MigrationSnapshotBatchClone200Response
from nylas_python_sdk.models.migration_snapshot_batch_clone_request import MigrationSnapshotBatchCloneRequest
from nylas_python_sdk.rest import ApiException
from pprint import pprint

# Defining the host is optional and defaults to https://api.us.nylas.com
# See configuration.py for a list of all supported configuration parameters.
configuration = nylas_python_sdk.Configuration(
    host = "https://api.us.nylas.com"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure Bearer authorization (NYLAS_API_KEY): NYLAS_API_KEY
configuration = nylas_python_sdk.Configuration(
    access_token = os.environ["BEARER_TOKEN"]
)

# Enter a context with an instance of the API client
async with nylas_python_sdk.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = nylas_python_sdk.AppMigrationApi(api_client)
    allow_invalid_grant_creation = True # bool | (Not supported for Microsoft) When `true`, Nylas creates invalid v3 grants with fake credentials for all connected accounts in your request. These grants act as placeholders that users can authenticate to later. (optional) (default to True)
    clone_exchange = True # bool | (Microsoft only) When `true`, Nylas creates invalid v3 grants with fake credentials for any Microsoft accounts that can't be automatically migrated. These grants act as placeholders that users can authenticate to later. (optional) (default to True)
    migration_snapshot_batch_clone_request = nylas_python_sdk.MigrationSnapshotBatchCloneRequest() # MigrationSnapshotBatchCloneRequest |  (optional)

    try:
        # Batch clone v2 accounts to v3 grants
        api_response = await api_instance.migration_snapshot_batch_clone(allow_invalid_grant_creation=allow_invalid_grant_creation, clone_exchange=clone_exchange, migration_snapshot_batch_clone_request=migration_snapshot_batch_clone_request)
        print("The response of AppMigrationApi->migration_snapshot_batch_clone:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling AppMigrationApi->migration_snapshot_batch_clone: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **allow_invalid_grant_creation** | **bool**| (Not supported for Microsoft) When &#x60;true&#x60;, Nylas creates invalid v3 grants with fake credentials for all connected accounts in your request. These grants act as placeholders that users can authenticate to later. | [optional] [default to True]
 **clone_exchange** | **bool**| (Microsoft only) When &#x60;true&#x60;, Nylas creates invalid v3 grants with fake credentials for any Microsoft accounts that can&#39;t be automatically migrated. These grants act as placeholders that users can authenticate to later. | [optional] [default to True]
 **migration_snapshot_batch_clone_request** | [**MigrationSnapshotBatchCloneRequest**](MigrationSnapshotBatchCloneRequest.md)|  | [optional] 

### Return type

[**MigrationSnapshotBatchClone200Response**](MigrationSnapshotBatchClone200Response.md)

### Authorization

[NYLAS_API_KEY](../README.md#NYLAS_API_KEY)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | Immediately returns a list of the two jobs for the migration run:, snapshot and batch clone. Those jobs continue to synchronously run in the background. |  -  |
**400** | Bad Request |  -  |
**401** | Not Authenticated |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

