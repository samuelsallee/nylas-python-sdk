# nylas_python_sdk.DataMigrationApi

All URIs are relative to *https://api.us.nylas.com*

Method | HTTP request | Description
------------- | ------------- | -------------
[**translate_v2id_to_provider_id**](DataMigrationApi.md#translate_v2id_to_provider_id) | **POST** /v3/migration-tools/translate | Translate v2 Nylas ID into v3 Provider ID


# **translate_v2id_to_provider_id**
> TranslateV2idToProviderId200Response translate_v2id_to_provider_id(translate_v2id_to_provider_id_request)

**Synchronous variant:** `translate_v2id_to_provider_id_sync(...)` — same parameters and return type, but blocks until completion instead of requiring `await`.

Translate v2 Nylas ID into v3 Provider ID

Use the connected account ID and a resource type, with an optional list of specific Nylas IDs, to get a response that contains a list of of Nylas IDs and their v3 Provider ID equivalents. Use this API as a one-time operation to translate v2 IDs into v3 Provider IDs. Do not use this API in your code logic as it very data intensive.

To use this endpoint, your v2 Nylas application needs to be linked to the equivalent v3 Nylas application. This endpoint does not work for objects in v2 accounts that have the provider set to `Outlook`.

By default, the API returns up to 3000 records for the requested resource type related to the v2 connected account, sorted by `created_at` date. If you specify a list of v2 Nylas IDs, the API returns the v3 Provider IDs for those specific IDs only.

Results are paginated, with a page size of 3000 results. If the response includes a `next_page_number` field, you can use that number in a request to get the next set of results. 

Also, there is a possibility to search results created only after certain Unix timestamp, in Nylas v2 database. To use this, add to body payload `start_from_timestamp` valid Unix timestamp.

The API is rate limited to 20 requests per second per Nylas application ID.

### IMAP folder resource ID

When you make a Translate ID request for an IMAP folder (`resource_type: folders`), Nylas returns its name in the `v3_resource_id` field. To get the resource ID for a specific folder, Base64 encode the folder name using the following format: `v0:<NYLAS_GRANT_ID>:<FOLDER_NAME>`.

### Example

* Bearer (NYLAS_API_KEY) Authentication (NYLAS_API_KEY):

```python
import nylas_python_sdk
from nylas_python_sdk.models.translate_v2id_to_provider_id200_response import TranslateV2idToProviderId200Response
from nylas_python_sdk.models.translate_v2id_to_provider_id_request import TranslateV2idToProviderIdRequest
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
    api_instance = nylas_python_sdk.DataMigrationApi(api_client)
    translate_v2id_to_provider_id_request = nylas_python_sdk.TranslateV2idToProviderIdRequest() # TranslateV2idToProviderIdRequest | 

    try:
        # Translate v2 Nylas ID into v3 Provider ID
        api_response = await api_instance.translate_v2id_to_provider_id(translate_v2id_to_provider_id_request)
        print("The response of DataMigrationApi->translate_v2id_to_provider_id:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling DataMigrationApi->translate_v2id_to_provider_id: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **translate_v2id_to_provider_id_request** | [**TranslateV2idToProviderIdRequest**](TranslateV2idToProviderIdRequest.md)|  | 

### Return type

[**TranslateV2idToProviderId200Response**](TranslateV2idToProviderId200Response.md)

### Authorization

[NYLAS_API_KEY](../README.md#NYLAS_API_KEY)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | Returns a JSON list of translated objects, with mapped v2 and translated v3 ids. |  -  |
**400** | Bad Request |  -  |
**401** | Not Authenticated |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

