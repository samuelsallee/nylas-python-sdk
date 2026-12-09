# nylas_python_sdk.ManageDomainsApi

All URIs are relative to *https://api.us.nylas.com*

Method | HTTP request | Description
------------- | ------------- | -------------
[**create_domain**](ManageDomainsApi.md#create_domain) | **POST** /v3/domains | Create domain
[**delete_domain**](ManageDomainsApi.md#delete_domain) | **DELETE** /v3/domains/{domain_id} | Delete domain
[**get_domain**](ManageDomainsApi.md#get_domain) | **GET** /v3/domains/{domain_id} | Get domain
[**get_domain_info**](ManageDomainsApi.md#get_domain_info) | **POST** /v3/domains/{domain_id}/info | Get domain info
[**list_domains**](ManageDomainsApi.md#list_domains) | **GET** /v3/domains | List domains
[**update_domain**](ManageDomainsApi.md#update_domain) | **PUT** /v3/domains/{domain_id} | Update domain
[**verify_domain**](ManageDomainsApi.md#verify_domain) | **POST** /v3/domains/{domain_id}/verify | Verify domain


# **create_domain**
> CreateDomain200Response create_domain(create_domain_request)

**Synchronous variant:** `create_domain_sync(...)` — same parameters and return type, but blocks until completion instead of requiring `await`.

Create domain

Registers a domain to your organization. To set up authentication, see [Create an IAM API key for domains](/docs/v3/email/domains/#create-an-iam-api-key-for-domains).

New domains start unverified. Before you use one with Transactional Send or Agent Accounts, [verify its DNS records](/docs/v3/email/domains/#verify-domain-dns-records).

Nylas returns a `400` error for unknown fields and for the `disabled`, `region`, `tenant_key`, `dkim_public_key`, and `dkim_submitted_at` fields. Nylas ignores the other read-only domain fields: `id`, `branded`, `organization_id`, `created_at`, `updated_at`, and the `verified_*` fields.

### Example

* Bearer (IAM API key) Authentication (IAM_API_KEY):

```python
import nylas_python_sdk
from nylas_python_sdk.models.create_domain200_response import CreateDomain200Response
from nylas_python_sdk.models.create_domain_request import CreateDomainRequest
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

# Configure Bearer authorization (IAM API key): IAM_API_KEY
configuration = nylas_python_sdk.Configuration(
    access_token = os.environ["BEARER_TOKEN"]
)

# Enter a context with an instance of the API client
async with nylas_python_sdk.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = nylas_python_sdk.ManageDomainsApi(api_client)
    create_domain_request = nylas_python_sdk.CreateDomainRequest() # CreateDomainRequest | 

    try:
        # Create domain
        api_response = await api_instance.create_domain(create_domain_request)
        print("The response of ManageDomainsApi->create_domain:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling ManageDomainsApi->create_domain: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **create_domain_request** | [**CreateDomainRequest**](CreateDomainRequest.md)|  | 

### Return type

[**CreateDomain200Response**](CreateDomain200Response.md)

### Authorization

[IAM_API_KEY](../README.md#IAM_API_KEY)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | OK |  -  |
**400** | Bad request. A field is missing or invalid, or the request body is malformed or includes a field that Nylas rejects. |  -  |
**401** | Unauthorized. The request doesn&#39;t include a valid IAM API key. |  -  |
**403** | The API key&#39;s principal is missing the required permission or an Organization binding. |  -  |
**429** | Rate limited. The provider or Nylas throttled the request. If a provider throttles a request and says how long to wait, the &#x60;Retry-After&#x60; header gives that number of seconds. When the header is missing, retry with exponential backoff. See [429 rate limit errors by provider](/docs/api/errors/400-response/#429-rate-limit-errors-by-provider). |  * Retry-After - The number of seconds to wait before retrying, rounded up. Present only when the provider, or Nylas for an Agent Account send, said how long to wait. <br>  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **delete_domain**
> DeleteApiKey200Response delete_domain(domain_id)

**Synchronous variant:** `delete_domain_sync(...)` — same parameters and return type, but blocks until completion instead of requiring `await`.

Delete domain

Deletes a domain from your organization.

Send the request without a body or query parameters.

### Example

* Bearer (IAM API key) Authentication (IAM_API_KEY):

```python
import nylas_python_sdk
from nylas_python_sdk.models.delete_api_key200_response import DeleteApiKey200Response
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

# Configure Bearer authorization (IAM API key): IAM_API_KEY
configuration = nylas_python_sdk.Configuration(
    access_token = os.environ["BEARER_TOKEN"]
)

# Enter a context with an instance of the API client
async with nylas_python_sdk.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = nylas_python_sdk.ManageDomainsApi(api_client)
    domain_id = '0a2171c6-c298-4671-8b82-d832a7fd5170' # str | The domain's ID or address.

    try:
        # Delete domain
        api_response = await api_instance.delete_domain(domain_id)
        print("The response of ManageDomainsApi->delete_domain:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling ManageDomainsApi->delete_domain: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **domain_id** | **str**| The domain&#39;s ID or address. | 

### Return type

[**DeleteApiKey200Response**](DeleteApiKey200Response.md)

### Authorization

[IAM_API_KEY](../README.md#IAM_API_KEY)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | OK |  -  |
**400** | Bad request. A field is missing or invalid, or the request body is malformed or includes a field that Nylas rejects. |  -  |
**401** | Unauthorized. The request doesn&#39;t include a valid IAM API key. |  -  |
**403** | Forbidden. The API key&#39;s principal is missing the required permission or an Organization binding, the domain is disabled, or the domain&#39;s sending is paused. |  -  |
**404** | Not found. No domain in your organization matches the ID or address. |  -  |
**409** | Conflict. The domain changed during the deletion, or another change to the domain is in progress. Retry the request. |  -  |
**429** | Rate limited. The provider or Nylas throttled the request. If a provider throttles a request and says how long to wait, the &#x60;Retry-After&#x60; header gives that number of seconds. When the header is missing, retry with exponential backoff. See [429 rate limit errors by provider](/docs/api/errors/400-response/#429-rate-limit-errors-by-provider). |  * Retry-After - The number of seconds to wait before retrying, rounded up. Present only when the provider, or Nylas for an Agent Account send, said how long to wait. <br>  |
**503** | Service unavailable. Nylas couldn&#39;t complete the request. Retry it. The error &#x60;type&#x60; is &#x60;service_unavailable&#x60;. |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **get_domain**
> GetDomain200Response get_domain(domain_id)

**Synchronous variant:** `get_domain_sync(...)` — same parameters and return type, but blocks until completion instead of requiring `await`.

Get domain

Returns a domain. You can use the domain address in place of the domain ID.

### Example

* Bearer (IAM API key) Authentication (IAM_API_KEY):

```python
import nylas_python_sdk
from nylas_python_sdk.models.get_domain200_response import GetDomain200Response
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

# Configure Bearer authorization (IAM API key): IAM_API_KEY
configuration = nylas_python_sdk.Configuration(
    access_token = os.environ["BEARER_TOKEN"]
)

# Enter a context with an instance of the API client
async with nylas_python_sdk.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = nylas_python_sdk.ManageDomainsApi(api_client)
    domain_id = '0a2171c6-c298-4671-8b82-d832a7fd5170' # str | The domain's ID or address.

    try:
        # Get domain
        api_response = await api_instance.get_domain(domain_id)
        print("The response of ManageDomainsApi->get_domain:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling ManageDomainsApi->get_domain: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **domain_id** | **str**| The domain&#39;s ID or address. | 

### Return type

[**GetDomain200Response**](GetDomain200Response.md)

### Authorization

[IAM_API_KEY](../README.md#IAM_API_KEY)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | OK |  -  |
**400** | Bad request. A field is missing or invalid, or the request body is malformed or includes a field that Nylas rejects. |  -  |
**401** | Unauthorized. The request doesn&#39;t include a valid IAM API key. |  -  |
**403** | The API key&#39;s principal is missing the required permission or an Organization binding. |  -  |
**404** | Not found. No domain in your organization matches the ID or address. |  -  |
**429** | Rate limited. The provider or Nylas throttled the request. If a provider throttles a request and says how long to wait, the &#x60;Retry-After&#x60; header gives that number of seconds. When the header is missing, retry with exponential backoff. See [429 rate limit errors by provider](/docs/api/errors/400-response/#429-rate-limit-errors-by-provider). |  * Retry-After - The number of seconds to wait before retrying, rounded up. Present only when the provider, or Nylas for an Agent Account send, said how long to wait. <br>  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **get_domain_info**
> GetDomainInfo200Response get_domain_info(domain_id, domain_verification_request)

**Synchronous variant:** `get_domain_info_sync(...)` — same parameters and return type, but blocks until completion instead of requiring `await`.

Get domain info

Returns the DNS record to add for one verification type.

Call this endpoint for each type you need, add the records at your DNS provider, then call [Verify domain](/docs/reference/api/manage-domains/verify-domain/). Record hosts are relative to your root domain. Record values expire after 2 days.

### Example

* Bearer (IAM API key) Authentication (IAM_API_KEY):

```python
import nylas_python_sdk
from nylas_python_sdk.models.domain_verification_request import DomainVerificationRequest
from nylas_python_sdk.models.get_domain_info200_response import GetDomainInfo200Response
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

# Configure Bearer authorization (IAM API key): IAM_API_KEY
configuration = nylas_python_sdk.Configuration(
    access_token = os.environ["BEARER_TOKEN"]
)

# Enter a context with an instance of the API client
async with nylas_python_sdk.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = nylas_python_sdk.ManageDomainsApi(api_client)
    domain_id = '0a2171c6-c298-4671-8b82-d832a7fd5170' # str | The domain's ID or address.
    domain_verification_request = {"type":"ownership"} # DomainVerificationRequest | 

    try:
        # Get domain info
        api_response = await api_instance.get_domain_info(domain_id, domain_verification_request)
        print("The response of ManageDomainsApi->get_domain_info:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling ManageDomainsApi->get_domain_info: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **domain_id** | **str**| The domain&#39;s ID or address. | 
 **domain_verification_request** | [**DomainVerificationRequest**](DomainVerificationRequest.md)|  | 

### Return type

[**GetDomainInfo200Response**](GetDomainInfo200Response.md)

### Authorization

[IAM_API_KEY](../README.md#IAM_API_KEY)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | OK |  -  |
**400** | Bad request. A field is missing or invalid, or the request body is malformed or includes a field that Nylas rejects. |  -  |
**401** | Unauthorized. The request doesn&#39;t include a valid IAM API key. |  -  |
**403** | Forbidden. The API key&#39;s principal is missing the required permission or an Organization binding, or the domain is disabled. |  -  |
**404** | Not found. No domain in your organization matches the ID or address. |  -  |
**409** | Conflict. The domain is already configured for sending elsewhere. Nylas returns this error for the &#x60;spf&#x60;, &#x60;feedback&#x60;, and &#x60;dkim&#x60; types. |  -  |
**429** | Rate limited. The provider or Nylas throttled the request. If a provider throttles a request and says how long to wait, the &#x60;Retry-After&#x60; header gives that number of seconds. When the header is missing, retry with exponential backoff. See [429 rate limit errors by provider](/docs/api/errors/400-response/#429-rate-limit-errors-by-provider). |  * Retry-After - The number of seconds to wait before retrying, rounded up. Present only when the provider, or Nylas for an Agent Account send, said how long to wait. <br>  |
**503** | Service unavailable. Nylas couldn&#39;t complete the request. Retry it. The error &#x60;type&#x60; is &#x60;service_unavailable&#x60;. |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **list_domains**
> ListDomains200Response list_domains(limit=limit, page_token=page_token, domain=domain, region=region)

**Synchronous variant:** `list_domains_sync(...)` — same parameters and return type, but blocks until completion instead of requiring `await`.

List domains

Lists your organization's domains, newest first.

To get the next page, pass `next_cursor` as `page_token`. Every page that returns domains includes `next_cursor`. You've reached the end of the list when a page returns no domains: `data` is `null` and the response doesn't include `next_cursor`.

### Example

* Bearer (IAM API key) Authentication (IAM_API_KEY):

```python
import nylas_python_sdk
from nylas_python_sdk.models.list_domains200_response import ListDomains200Response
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

# Configure Bearer authorization (IAM API key): IAM_API_KEY
configuration = nylas_python_sdk.Configuration(
    access_token = os.environ["BEARER_TOKEN"]
)

# Enter a context with an instance of the API client
async with nylas_python_sdk.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = nylas_python_sdk.ManageDomainsApi(api_client)
    limit = 10 # int | The maximum number of domains to return. (optional) (default to 10)
    page_token = 'page_token_example' # str | The `next_cursor` value from the previous response. (optional)
    domain = 'mail.example.com' # str | Return only the domain with this address. (optional)
    region = 'us' # str | Return only domains in this region, such as `us` or `eu`. Nylas matches the value exactly. A value that matches no domains returns an empty result. (optional)

    try:
        # List domains
        api_response = await api_instance.list_domains(limit=limit, page_token=page_token, domain=domain, region=region)
        print("The response of ManageDomainsApi->list_domains:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling ManageDomainsApi->list_domains: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **limit** | **int**| The maximum number of domains to return. | [optional] [default to 10]
 **page_token** | **str**| The &#x60;next_cursor&#x60; value from the previous response. | [optional] 
 **domain** | **str**| Return only the domain with this address. | [optional] 
 **region** | **str**| Return only domains in this region, such as &#x60;us&#x60; or &#x60;eu&#x60;. Nylas matches the value exactly. A value that matches no domains returns an empty result. | [optional] 

### Return type

[**ListDomains200Response**](ListDomains200Response.md)

### Authorization

[IAM_API_KEY](../README.md#IAM_API_KEY)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | OK |  -  |
**400** | Bad request. A field is missing or invalid, or the request body is malformed or includes a field that Nylas rejects. |  -  |
**401** | Unauthorized. The request doesn&#39;t include a valid IAM API key. |  -  |
**403** | The API key&#39;s principal is missing the required permission or an Organization binding. |  -  |
**429** | Rate limited. The provider or Nylas throttled the request. If a provider throttles a request and says how long to wait, the &#x60;Retry-After&#x60; header gives that number of seconds. When the header is missing, retry with exponential backoff. See [429 rate limit errors by provider](/docs/api/errors/400-response/#429-rate-limit-errors-by-provider). |  * Retry-After - The number of seconds to wait before retrying, rounded up. Present only when the provider, or Nylas for an Agent Account send, said how long to wait. <br>  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **update_domain**
> UpdateDomain200Response update_domain(domain_id, update_domain_request)

**Synchronous variant:** `update_domain_sync(...)` — same parameters and return type, but blocks until completion instead of requiring `await`.

Update domain

Renames a domain.

`name` is the only field you can change. To use a different address, register a new domain and delete the old one.

Nylas returns a `400` error for `domain_address`, `disabled`, and unknown fields. Nylas ignores the other read-only domain fields. A request with an empty JSON object returns `200` and sets a new `updated_at`.

### Example

* Bearer (IAM API key) Authentication (IAM_API_KEY):

```python
import nylas_python_sdk
from nylas_python_sdk.models.update_domain200_response import UpdateDomain200Response
from nylas_python_sdk.models.update_domain_request import UpdateDomainRequest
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

# Configure Bearer authorization (IAM API key): IAM_API_KEY
configuration = nylas_python_sdk.Configuration(
    access_token = os.environ["BEARER_TOKEN"]
)

# Enter a context with an instance of the API client
async with nylas_python_sdk.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = nylas_python_sdk.ManageDomainsApi(api_client)
    domain_id = '0a2171c6-c298-4671-8b82-d832a7fd5170' # str | The domain's ID or address.
    update_domain_request = nylas_python_sdk.UpdateDomainRequest() # UpdateDomainRequest | 

    try:
        # Update domain
        api_response = await api_instance.update_domain(domain_id, update_domain_request)
        print("The response of ManageDomainsApi->update_domain:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling ManageDomainsApi->update_domain: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **domain_id** | **str**| The domain&#39;s ID or address. | 
 **update_domain_request** | [**UpdateDomainRequest**](UpdateDomainRequest.md)|  | 

### Return type

[**UpdateDomain200Response**](UpdateDomain200Response.md)

### Authorization

[IAM_API_KEY](../README.md#IAM_API_KEY)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | OK. The response only includes &#x60;updated_at&#x60; and, when you send one, the new name. |  -  |
**400** | Bad request. A field is missing or invalid, or the request body is malformed or includes a field that Nylas rejects. |  -  |
**401** | Unauthorized. The request doesn&#39;t include a valid IAM API key. |  -  |
**403** | The API key&#39;s principal is missing the required permission or an Organization binding. |  -  |
**404** | Not found. No domain in your organization matches the ID or address. |  -  |
**429** | Rate limited. The provider or Nylas throttled the request. If a provider throttles a request and says how long to wait, the &#x60;Retry-After&#x60; header gives that number of seconds. When the header is missing, retry with exponential backoff. See [429 rate limit errors by provider](/docs/api/errors/400-response/#429-rate-limit-errors-by-provider). |  * Retry-After - The number of seconds to wait before retrying, rounded up. Present only when the provider, or Nylas for an Agent Account send, said how long to wait. <br>  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **verify_domain**
> VerifyDomain200Response verify_domain(domain_id, domain_verification_request)

**Synchronous variant:** `verify_domain_sync(...)` — same parameters and return type, but blocks until completion instead of requiring `await`.

Verify domain

Checks the DNS record for one verification type.

The response is `200` whether or not the record is verified, so check `status`. If it's `failed`, wait a few minutes and try again. SPF, DKIM, and feedback records can take a few minutes to verify.

### Example

* Bearer (IAM API key) Authentication (IAM_API_KEY):

```python
import nylas_python_sdk
from nylas_python_sdk.models.domain_verification_request import DomainVerificationRequest
from nylas_python_sdk.models.verify_domain200_response import VerifyDomain200Response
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

# Configure Bearer authorization (IAM API key): IAM_API_KEY
configuration = nylas_python_sdk.Configuration(
    access_token = os.environ["BEARER_TOKEN"]
)

# Enter a context with an instance of the API client
async with nylas_python_sdk.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = nylas_python_sdk.ManageDomainsApi(api_client)
    domain_id = '0a2171c6-c298-4671-8b82-d832a7fd5170' # str | The domain's ID or address.
    domain_verification_request = {"type":"dkim"} # DomainVerificationRequest | 

    try:
        # Verify domain
        api_response = await api_instance.verify_domain(domain_id, domain_verification_request)
        print("The response of ManageDomainsApi->verify_domain:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling ManageDomainsApi->verify_domain: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **domain_id** | **str**| The domain&#39;s ID or address. | 
 **domain_verification_request** | [**DomainVerificationRequest**](DomainVerificationRequest.md)|  | 

### Return type

[**VerifyDomain200Response**](VerifyDomain200Response.md)

### Authorization

[IAM_API_KEY](../README.md#IAM_API_KEY)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | OK |  -  |
**400** | Bad request. A field is missing or invalid, or the request body is malformed or includes a field that Nylas rejects. |  -  |
**401** | Unauthorized. The request doesn&#39;t include a valid IAM API key. |  -  |
**403** | Forbidden. The API key&#39;s principal is missing the required permission or an Organization binding, or the domain is disabled. |  -  |
**404** | Not found. No domain in your organization matches the ID or address. |  -  |
**429** | Rate limited. The provider or Nylas throttled the request. If a provider throttles a request and says how long to wait, the &#x60;Retry-After&#x60; header gives that number of seconds. When the header is missing, retry with exponential backoff. See [429 rate limit errors by provider](/docs/api/errors/400-response/#429-rate-limit-errors-by-provider). |  * Retry-After - The number of seconds to wait before retrying, rounded up. Present only when the provider, or Nylas for an Agent Account send, said how long to wait. <br>  |
**503** | Service unavailable. Nylas couldn&#39;t complete the request. Retry it. The error &#x60;type&#x60; is &#x60;service_unavailable&#x60;. |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

