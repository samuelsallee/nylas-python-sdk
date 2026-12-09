# nylas_python_sdk.ContactsApi

All URIs are relative to *https://api.us.nylas.com*

Method | HTTP request | Description
------------- | ------------- | -------------
[**delete_contact**](ContactsApi.md#delete_contact) | **DELETE** /v3/grants/{grant_id}/contacts/{contact_id} | Delete a contact
[**get_contact**](ContactsApi.md#get_contact) | **GET** /v3/grants/{grant_id}/contacts/{contact_id} | Return a contact
[**list_contact**](ContactsApi.md#list_contact) | **GET** /v3/grants/{grant_id}/contacts | Return all contacts
[**list_contact_groups**](ContactsApi.md#list_contact_groups) | **GET** /v3/grants/{grant_id}/contacts/groups | Return all Contact Groups
[**post_contact**](ContactsApi.md#post_contact) | **POST** /v3/grants/{grant_id}/contacts | Create contact
[**put_contact**](ContactsApi.md#put_contact) | **PUT** /v3/grants/{grant_id}/contacts/{contact_id} | Update a contact


# **delete_contact**
> DeleteBookingsId200Response delete_contact(grant_id, contact_id)

**Synchronous variant:** `delete_contact_sync(...)` — same parameters and return type, but blocks until completion instead of requiring `await`.

Delete a contact

Delete a contact from the user's address book and clean up its Nylas-managed metadata. See
[Contact sources](/docs/v3/email/contacts/#contact-sources) for source-specific behavior.

### Example

* Bearer (NYLAS_ACCESS_TOKEN) Authentication (ACCESS_TOKEN):
* Bearer (NYLAS_API_KEY) Authentication (NYLAS_API_KEY):

```python
import nylas_python_sdk
from nylas_python_sdk.models.delete_bookings_id200_response import DeleteBookingsId200Response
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

# Configure Bearer authorization (NYLAS_ACCESS_TOKEN): ACCESS_TOKEN
configuration = nylas_python_sdk.Configuration(
    access_token = os.environ["BEARER_TOKEN"]
)

# Configure Bearer authorization (NYLAS_API_KEY): NYLAS_API_KEY
configuration = nylas_python_sdk.Configuration(
    access_token = os.environ["BEARER_TOKEN"]
)

# Enter a context with an instance of the API client
async with nylas_python_sdk.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = nylas_python_sdk.ContactsApi(api_client)
    grant_id = 'grant_id_example' # str | ID of the grant to access. Use `/me/` to refer to the grant associated with an access token.
    contact_id = 'contact_id_example' # str | ID of the contact to access. Nylas recommends you URL-encode this field, or you might receive a [`404` error](/docs/api/errors/400-response/) if the ID contains special characters (for example, `#`).

    try:
        # Delete a contact
        api_response = await api_instance.delete_contact(grant_id, contact_id)
        print("The response of ContactsApi->delete_contact:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling ContactsApi->delete_contact: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **grant_id** | **str**| ID of the grant to access. Use &#x60;/me/&#x60; to refer to the grant associated with an access token. | 
 **contact_id** | **str**| ID of the contact to access. Nylas recommends you URL-encode this field, or you might receive a [&#x60;404&#x60; error](/docs/api/errors/400-response/) if the ID contains special characters (for example, &#x60;#&#x60;). | 

### Return type

[**DeleteBookingsId200Response**](DeleteBookingsId200Response.md)

### Authorization

[ACCESS_TOKEN](../README.md#ACCESS_TOKEN), [NYLAS_API_KEY](../README.md#NYLAS_API_KEY)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | Delete Succeeded |  -  |
**400** | Bad Request |  -  |
**401** | Unauthorized |  -  |
**403** | Forbidden |  -  |
**404** | Not Found |  -  |
**409** | Conflict |  -  |
**429** | Rate limited. The provider or Nylas throttled the request. If a provider throttles a request and says how long to wait, the &#x60;Retry-After&#x60; header gives that number of seconds. When the header is missing, retry with exponential backoff. See [429 rate limit errors by provider](/docs/api/errors/400-response/#429-rate-limit-errors-by-provider). |  * Retry-After - The number of seconds to wait before retrying, rounded up. Present only when the provider, or Nylas for an Agent Account send, said how long to wait. <br>  |
**504** | Provider Failure |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **get_contact**
> InlineObject60 get_contact(grant_id, contact_id, select=select, profile_picture=profile_picture)

**Synchronous variant:** `get_contact_sync(...)` — same parameters and return type, but blocks until completion instead of requiring `await`.

Return a contact

Return a contact by ID.

### Example

* Bearer (NYLAS_ACCESS_TOKEN) Authentication (ACCESS_TOKEN):
* Bearer (NYLAS_API_KEY) Authentication (NYLAS_API_KEY):

```python
import nylas_python_sdk
from nylas_python_sdk.models.inline_object60 import InlineObject60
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

# Configure Bearer authorization (NYLAS_ACCESS_TOKEN): ACCESS_TOKEN
configuration = nylas_python_sdk.Configuration(
    access_token = os.environ["BEARER_TOKEN"]
)

# Configure Bearer authorization (NYLAS_API_KEY): NYLAS_API_KEY
configuration = nylas_python_sdk.Configuration(
    access_token = os.environ["BEARER_TOKEN"]
)

# Enter a context with an instance of the API client
async with nylas_python_sdk.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = nylas_python_sdk.ContactsApi(api_client)
    grant_id = 'grant_id_example' # str | ID of the grant to access. Use `/me/` to refer to the grant associated with an access token.
    contact_id = 'contact_id_example' # str | ID of the contact to access. Nylas recommends you URL-encode this field, or you might receive a [`404` error](/docs/api/errors/400-response/) if the ID contains special characters (for example, `#`).
    select = 'select_example' # str | Specify fields that you want Nylas to return, as a comma-separated list (for example, `select=id,updated_at`). This allows you to receive only the portion of object data that you're interested in. You can use `select` to optimize response size and reduce latency by limiting queries to only the information that you need. (optional)
    profile_picture = True # bool | If `true` and `picture_url` is present, the response includes a Base64 binary data blob that you can use to view information as an image file (for example, a JPEG). See [Contacts limitations](/docs/v3/email/contacts/#contacts-limitations) for provider support. (optional)

    try:
        # Return a contact
        api_response = await api_instance.get_contact(grant_id, contact_id, select=select, profile_picture=profile_picture)
        print("The response of ContactsApi->get_contact:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling ContactsApi->get_contact: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **grant_id** | **str**| ID of the grant to access. Use &#x60;/me/&#x60; to refer to the grant associated with an access token. | 
 **contact_id** | **str**| ID of the contact to access. Nylas recommends you URL-encode this field, or you might receive a [&#x60;404&#x60; error](/docs/api/errors/400-response/) if the ID contains special characters (for example, &#x60;#&#x60;). | 
 **select** | **str**| Specify fields that you want Nylas to return, as a comma-separated list (for example, &#x60;select&#x3D;id,updated_at&#x60;). This allows you to receive only the portion of object data that you&#39;re interested in. You can use &#x60;select&#x60; to optimize response size and reduce latency by limiting queries to only the information that you need. | [optional] 
 **profile_picture** | **bool**| If &#x60;true&#x60; and &#x60;picture_url&#x60; is present, the response includes a Base64 binary data blob that you can use to view information as an image file (for example, a JPEG). See [Contacts limitations](/docs/v3/email/contacts/#contacts-limitations) for provider support. | [optional] 

### Return type

[**InlineObject60**](InlineObject60.md)

### Authorization

[ACCESS_TOKEN](../README.md#ACCESS_TOKEN), [NYLAS_API_KEY](../README.md#NYLAS_API_KEY)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | Contact |  -  |
**400** | Bad Request |  -  |
**401** | Unauthorized |  -  |
**403** | Forbidden |  -  |
**404** | Not Found |  -  |
**429** | Rate limited. The provider or Nylas throttled the request. If a provider throttles a request and says how long to wait, the &#x60;Retry-After&#x60; header gives that number of seconds. When the header is missing, retry with exponential backoff. See [429 rate limit errors by provider](/docs/api/errors/400-response/#429-rate-limit-errors-by-provider). |  * Retry-After - The number of seconds to wait before retrying, rounded up. Present only when the provider, or Nylas for an Agent Account send, said how long to wait. <br>  |
**504** | Provider Failure |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **list_contact**
> InlineObject58 list_contact(grant_id, limit=limit, page_token=page_token, metadata_pair=metadata_pair, select=select, email=email, phone_number=phone_number, source=source, group=group, recurse=recurse)

**Synchronous variant:** `list_contact_sync(...)` — same parameters and return type, but blocks until completion instead of requiring `await`.

Return all contacts

Return contacts from a user's selected source. See
[Contact sources](/docs/v3/email/contacts/#contact-sources) for provider-specific behavior.

Results include Nylas-managed Contact metadata. When `metadata_pair` is present, you can't also
use `email`, `phone_number`, `group`, `recurse`, or a non-default `source`. You can use `limit`
and `page_token` with `metadata_pair`. If a metadata record points to a contact that no longer
exists at the provider, Nylas removes the stale record while resolving the query.

### Example

* Bearer (NYLAS_ACCESS_TOKEN) Authentication (ACCESS_TOKEN):
* Bearer (NYLAS_API_KEY) Authentication (NYLAS_API_KEY):

```python
import nylas_python_sdk
from nylas_python_sdk.models.inline_object58 import InlineObject58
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

# Configure Bearer authorization (NYLAS_ACCESS_TOKEN): ACCESS_TOKEN
configuration = nylas_python_sdk.Configuration(
    access_token = os.environ["BEARER_TOKEN"]
)

# Configure Bearer authorization (NYLAS_API_KEY): NYLAS_API_KEY
configuration = nylas_python_sdk.Configuration(
    access_token = os.environ["BEARER_TOKEN"]
)

# Enter a context with an instance of the API client
async with nylas_python_sdk.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = nylas_python_sdk.ContactsApi(api_client)
    grant_id = 'grant_id_example' # str | ID of the grant to access. Use `/me/` to refer to the grant associated with an access token.
    limit = 30 # int | The maximum number of objects to return. See [Pagination](/docs/reference/api/#pagination) for more information. (optional) (default to 30)
    page_token = 'page_token_example' # str | An identifier that specifies which page of data to return. You can get this value from the `next_cursor` response field. See [Pagination](/docs/reference/api/#pagination) for more information. (optional)
    metadata_pair = 'metadata_pair_example' # str | Pass one indexed metadata key/value pair (for example, `?metadata_pair=key1:value`) to search for objects. The key must be `key1`, `key2`, `key3`, `key4`, or `key5`. See [Metadata](/docs/reference/api/#metadata) for more information. (optional)
    select = 'select_example' # str | Specify fields that you want Nylas to return, as a comma-separated list (for example, `select=id,updated_at`). This allows you to receive only the portion of object data that you're interested in. You can use `select` to optimize response size and reduce latency by limiting queries to only the information that you need. (optional)
    email = 'email_example' # str | Returns the contacts containing the specified email address. (optional)
    phone_number = 'phone_number_example' # str | (Google, IMAP, iCloud, Yahoo, and EWS only) Returns contacts containing the specified phone number. (optional)
    source = 'address_book' # str | Returns contacts from the user's address book, domain, or contacts generated automatically from message participants. Pass exactly one of `address_book`, `domain`, or `inbox`. See [Contact sources](/docs/v3/email/contacts/#contact-sources) for provider availability and behavior. (optional) (default to 'address_book')
    group = 'group_example' # str | (Not supported for EWS) Returns the contacts included in the specified Contact Group. (optional)
    recurse = 'recurse_example' # str | (Microsoft Only) When `true`, returns the contacts in the specified Contact Group subgroups. The recursion goes only one level deep. (optional)

    try:
        # Return all contacts
        api_response = await api_instance.list_contact(grant_id, limit=limit, page_token=page_token, metadata_pair=metadata_pair, select=select, email=email, phone_number=phone_number, source=source, group=group, recurse=recurse)
        print("The response of ContactsApi->list_contact:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling ContactsApi->list_contact: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **grant_id** | **str**| ID of the grant to access. Use &#x60;/me/&#x60; to refer to the grant associated with an access token. | 
 **limit** | **int**| The maximum number of objects to return. See [Pagination](/docs/reference/api/#pagination) for more information. | [optional] [default to 30]
 **page_token** | **str**| An identifier that specifies which page of data to return. You can get this value from the &#x60;next_cursor&#x60; response field. See [Pagination](/docs/reference/api/#pagination) for more information. | [optional] 
 **metadata_pair** | **str**| Pass one indexed metadata key/value pair (for example, &#x60;?metadata_pair&#x3D;key1:value&#x60;) to search for objects. The key must be &#x60;key1&#x60;, &#x60;key2&#x60;, &#x60;key3&#x60;, &#x60;key4&#x60;, or &#x60;key5&#x60;. See [Metadata](/docs/reference/api/#metadata) for more information. | [optional] 
 **select** | **str**| Specify fields that you want Nylas to return, as a comma-separated list (for example, &#x60;select&#x3D;id,updated_at&#x60;). This allows you to receive only the portion of object data that you&#39;re interested in. You can use &#x60;select&#x60; to optimize response size and reduce latency by limiting queries to only the information that you need. | [optional] 
 **email** | **str**| Returns the contacts containing the specified email address. | [optional] 
 **phone_number** | **str**| (Google, IMAP, iCloud, Yahoo, and EWS only) Returns contacts containing the specified phone number. | [optional] 
 **source** | **str**| Returns contacts from the user&#39;s address book, domain, or contacts generated automatically from message participants. Pass exactly one of &#x60;address_book&#x60;, &#x60;domain&#x60;, or &#x60;inbox&#x60;. See [Contact sources](/docs/v3/email/contacts/#contact-sources) for provider availability and behavior. | [optional] [default to &#39;address_book&#39;]
 **group** | **str**| (Not supported for EWS) Returns the contacts included in the specified Contact Group. | [optional] 
 **recurse** | **str**| (Microsoft Only) When &#x60;true&#x60;, returns the contacts in the specified Contact Group subgroups. The recursion goes only one level deep. | [optional] 

### Return type

[**InlineObject58**](InlineObject58.md)

### Authorization

[ACCESS_TOKEN](../README.md#ACCESS_TOKEN), [NYLAS_API_KEY](../README.md#NYLAS_API_KEY)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | Contacts |  -  |
**400** | Bad Request |  -  |
**401** | Unauthorized |  -  |
**403** | Forbidden |  -  |
**429** | Rate limited. The provider or Nylas throttled the request. If a provider throttles a request and says how long to wait, the &#x60;Retry-After&#x60; header gives that number of seconds. When the header is missing, retry with exponential backoff. See [429 rate limit errors by provider](/docs/api/errors/400-response/#429-rate-limit-errors-by-provider). |  * Retry-After - The number of seconds to wait before retrying, rounded up. Present only when the provider, or Nylas for an Agent Account send, said how long to wait. <br>  |
**504** | Provider Failure |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **list_contact_groups**
> InlineObject61 list_contact_groups(grant_id, limit=limit, page_token=page_token, select=select)

**Synchronous variant:** `list_contact_groups_sync(...)` — same parameters and return type, but blocks until completion instead of requiring `await`.

Return all Contact Groups

Return the Contact Groups associated with a grant. This endpoint is supported for Google,
Microsoft, iCloud, and Yahoo grants. It is not supported for EWS, IMAP, or Agent Account grants. See
[Work with Contact Groups](/docs/cookbook/contacts/contact-groups/) for provider-specific
behavior.

### Example

* Bearer (NYLAS_ACCESS_TOKEN) Authentication (ACCESS_TOKEN):
* Bearer (NYLAS_API_KEY) Authentication (NYLAS_API_KEY):

```python
import nylas_python_sdk
from nylas_python_sdk.models.inline_object61 import InlineObject61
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

# Configure Bearer authorization (NYLAS_ACCESS_TOKEN): ACCESS_TOKEN
configuration = nylas_python_sdk.Configuration(
    access_token = os.environ["BEARER_TOKEN"]
)

# Configure Bearer authorization (NYLAS_API_KEY): NYLAS_API_KEY
configuration = nylas_python_sdk.Configuration(
    access_token = os.environ["BEARER_TOKEN"]
)

# Enter a context with an instance of the API client
async with nylas_python_sdk.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = nylas_python_sdk.ContactsApi(api_client)
    grant_id = 'grant_id_example' # str | ID of the grant to access. Use `/me/` to refer to the grant associated with an access token.
    limit = 30 # int | The maximum number of objects to return. See [Pagination](/docs/reference/api/#pagination) for more information. (optional) (default to 30)
    page_token = 'page_token_example' # str | An identifier that specifies which page of data to return. You can get this value from the `next_cursor` response field. See [Pagination](/docs/reference/api/#pagination) for more information. (optional)
    select = 'select_example' # str | Specify fields that you want Nylas to return, as a comma-separated list (for example, `select=id,updated_at`). This allows you to receive only the portion of object data that you're interested in. You can use `select` to optimize response size and reduce latency by limiting queries to only the information that you need. (optional)

    try:
        # Return all Contact Groups
        api_response = await api_instance.list_contact_groups(grant_id, limit=limit, page_token=page_token, select=select)
        print("The response of ContactsApi->list_contact_groups:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling ContactsApi->list_contact_groups: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **grant_id** | **str**| ID of the grant to access. Use &#x60;/me/&#x60; to refer to the grant associated with an access token. | 
 **limit** | **int**| The maximum number of objects to return. See [Pagination](/docs/reference/api/#pagination) for more information. | [optional] [default to 30]
 **page_token** | **str**| An identifier that specifies which page of data to return. You can get this value from the &#x60;next_cursor&#x60; response field. See [Pagination](/docs/reference/api/#pagination) for more information. | [optional] 
 **select** | **str**| Specify fields that you want Nylas to return, as a comma-separated list (for example, &#x60;select&#x3D;id,updated_at&#x60;). This allows you to receive only the portion of object data that you&#39;re interested in. You can use &#x60;select&#x60; to optimize response size and reduce latency by limiting queries to only the information that you need. | [optional] 

### Return type

[**InlineObject61**](InlineObject61.md)

### Authorization

[ACCESS_TOKEN](../README.md#ACCESS_TOKEN), [NYLAS_API_KEY](../README.md#NYLAS_API_KEY)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | Contact Groups |  -  |
**400** | Bad Request |  -  |
**401** | Unauthorized |  -  |
**403** | Forbidden |  -  |
**429** | Rate limited. The provider or Nylas throttled the request. If a provider throttles a request and says how long to wait, the &#x60;Retry-After&#x60; header gives that number of seconds. When the header is missing, retry with exponential backoff. See [429 rate limit errors by provider](/docs/api/errors/400-response/#429-rate-limit-errors-by-provider). |  * Retry-After - The number of seconds to wait before retrying, rounded up. Present only when the provider, or Nylas for an Agent Account send, said how long to wait. <br>  |
**504** | Provider Failure |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **post_contact**
> InlineObject59 post_contact(grant_id, select=select, post_contact_request=post_contact_request)

**Synchronous variant:** `post_contact_sync(...)` — same parameters and return type, but blocks until completion instead of requiring `await`.

Create contact

Create a contact in a user's address book. New contacts use `source=address_book`. See
[Contact sources](/docs/v3/email/contacts/#contact-sources) for provider-specific behavior.

You can attach Nylas-managed metadata to the Contact object. Nylas stores metadata separately
from the provider contact, so the provider write and metadata write are not atomic.

### Example

* Bearer (NYLAS_ACCESS_TOKEN) Authentication (ACCESS_TOKEN):
* Bearer (NYLAS_API_KEY) Authentication (NYLAS_API_KEY):

```python
import nylas_python_sdk
from nylas_python_sdk.models.inline_object59 import InlineObject59
from nylas_python_sdk.models.post_contact_request import PostContactRequest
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

# Configure Bearer authorization (NYLAS_ACCESS_TOKEN): ACCESS_TOKEN
configuration = nylas_python_sdk.Configuration(
    access_token = os.environ["BEARER_TOKEN"]
)

# Configure Bearer authorization (NYLAS_API_KEY): NYLAS_API_KEY
configuration = nylas_python_sdk.Configuration(
    access_token = os.environ["BEARER_TOKEN"]
)

# Enter a context with an instance of the API client
async with nylas_python_sdk.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = nylas_python_sdk.ContactsApi(api_client)
    grant_id = 'grant_id_example' # str | ID of the grant to access. Use `/me/` to refer to the grant associated with an access token.
    select = 'select_example' # str | Specify fields that you want Nylas to return, as a comma-separated list (for example, `select=id,updated_at`). This allows you to receive only the portion of object data that you're interested in. You can use `select` to optimize response size and reduce latency by limiting queries to only the information that you need. (optional)
    post_contact_request = {birthday=1960-12-31, company_name=Nylas, emails=[{email=john@example.com, type=work}, {email=johnisacooldad@example.com, type=home}], given_name=John, groups=[{id=starred}, {id=friends}], im_addresses=[{type=jabber, im_address=myjabberaddress}, {type=msn, im_address=mymsnaddress}], job_title=Software Engineer, manager_name=Bill, middle_name=Jacob, metadata={key1=customer-123, crm_record=crm-456}, nickname=JD, notes=Loves Ramen, office_location=123 Main Street, phone_numbers=[{number=+1-555-555-5555, type=work}, {number=+1-555-555-5556, type=home}], physical_addresses=[{type=work, street_address=123 Main Street, postal_code=94107, state=CA, country=USA, city=San Francisco}, {type=home, street_address=456 Main Street, postal_code=94107, state=CA, country=USA, city=San Francisco}], source=address_book, suffix=Jr., surname=Doe, web_pages=[{type=work, url=https://www.linkedin.com/in/johndoe}, {type=home, url=https://www.johndoe.com}]} # PostContactRequest |  (optional)

    try:
        # Create contact
        api_response = await api_instance.post_contact(grant_id, select=select, post_contact_request=post_contact_request)
        print("The response of ContactsApi->post_contact:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling ContactsApi->post_contact: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **grant_id** | **str**| ID of the grant to access. Use &#x60;/me/&#x60; to refer to the grant associated with an access token. | 
 **select** | **str**| Specify fields that you want Nylas to return, as a comma-separated list (for example, &#x60;select&#x3D;id,updated_at&#x60;). This allows you to receive only the portion of object data that you&#39;re interested in. You can use &#x60;select&#x60; to optimize response size and reduce latency by limiting queries to only the information that you need. | [optional] 
 **post_contact_request** | [**PostContactRequest**](PostContactRequest.md)|  | [optional] 

### Return type

[**InlineObject59**](InlineObject59.md)

### Authorization

[ACCESS_TOKEN](../README.md#ACCESS_TOKEN), [NYLAS_API_KEY](../README.md#NYLAS_API_KEY)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | Contact |  -  |
**400** | Bad Request |  -  |
**401** | Unauthorized |  -  |
**403** | Forbidden |  -  |
**409** | Conflict |  -  |
**429** | Rate limited. The provider or Nylas throttled the request. If a provider throttles a request and says how long to wait, the &#x60;Retry-After&#x60; header gives that number of seconds. When the header is missing, retry with exponential backoff. See [429 rate limit errors by provider](/docs/api/errors/400-response/#429-rate-limit-errors-by-provider). |  * Retry-After - The number of seconds to wait before retrying, rounded up. Present only when the provider, or Nylas for an Agent Account send, said how long to wait. <br>  |
**504** | Provider Failure |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **put_contact**
> InlineObject59 put_contact(grant_id, contact_id, select=select, put_contact_request=put_contact_request)

**Synchronous variant:** `put_contact_sync(...)` — same parameters and return type, but blocks until completion instead of requiring `await`.

Update a contact

Updates the specified contact from the user's address book.

When you make a `PUT` request, Nylas replaces all data in the nested object with the information
included in your request. For more information, see
[Updating objects](/docs/reference/api/#updating-objects).

For `metadata`, omission preserves the existing object, a supplied object replaces it, and `{}`
clears it. A request containing only `metadata` updates Nylas-managed metadata without writing to
the provider. Provider fields and metadata are stored by different systems, so a request that
changes both is not atomic.

For Agent Account grants, Nylas ignores `metadata` and `groups` in the request.

See [Contact sources](/docs/v3/email/contacts/#contact-sources) for source-specific update
behavior.

### Example

* Bearer (NYLAS_ACCESS_TOKEN) Authentication (ACCESS_TOKEN):
* Bearer (NYLAS_API_KEY) Authentication (NYLAS_API_KEY):

```python
import nylas_python_sdk
from nylas_python_sdk.models.inline_object59 import InlineObject59
from nylas_python_sdk.models.put_contact_request import PutContactRequest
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

# Configure Bearer authorization (NYLAS_ACCESS_TOKEN): ACCESS_TOKEN
configuration = nylas_python_sdk.Configuration(
    access_token = os.environ["BEARER_TOKEN"]
)

# Configure Bearer authorization (NYLAS_API_KEY): NYLAS_API_KEY
configuration = nylas_python_sdk.Configuration(
    access_token = os.environ["BEARER_TOKEN"]
)

# Enter a context with an instance of the API client
async with nylas_python_sdk.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = nylas_python_sdk.ContactsApi(api_client)
    grant_id = 'grant_id_example' # str | ID of the grant to access. Use `/me/` to refer to the grant associated with an access token.
    contact_id = 'contact_id_example' # str | ID of the contact to access. Nylas recommends you URL-encode this field, or you might receive a [`404` error](/docs/api/errors/400-response/) if the ID contains special characters (for example, `#`).
    select = 'select_example' # str | Specify fields that you want Nylas to return, as a comma-separated list (for example, `select=id,updated_at`). This allows you to receive only the portion of object data that you're interested in. You can use `select` to optimize response size and reduce latency by limiting queries to only the information that you need. (optional)
    put_contact_request = {given_name=Leyah, surname=Miller, metadata={key1=customer-123, crm_record=crm-789}} # PutContactRequest |  (optional)

    try:
        # Update a contact
        api_response = await api_instance.put_contact(grant_id, contact_id, select=select, put_contact_request=put_contact_request)
        print("The response of ContactsApi->put_contact:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling ContactsApi->put_contact: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **grant_id** | **str**| ID of the grant to access. Use &#x60;/me/&#x60; to refer to the grant associated with an access token. | 
 **contact_id** | **str**| ID of the contact to access. Nylas recommends you URL-encode this field, or you might receive a [&#x60;404&#x60; error](/docs/api/errors/400-response/) if the ID contains special characters (for example, &#x60;#&#x60;). | 
 **select** | **str**| Specify fields that you want Nylas to return, as a comma-separated list (for example, &#x60;select&#x3D;id,updated_at&#x60;). This allows you to receive only the portion of object data that you&#39;re interested in. You can use &#x60;select&#x60; to optimize response size and reduce latency by limiting queries to only the information that you need. | [optional] 
 **put_contact_request** | [**PutContactRequest**](PutContactRequest.md)|  | [optional] 

### Return type

[**InlineObject59**](InlineObject59.md)

### Authorization

[ACCESS_TOKEN](../README.md#ACCESS_TOKEN), [NYLAS_API_KEY](../README.md#NYLAS_API_KEY)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | Contact |  -  |
**400** | Bad Request |  -  |
**401** | Unauthorized |  -  |
**403** | Forbidden |  -  |
**404** | Not Found |  -  |
**409** | Conflict |  -  |
**429** | Rate limited. The provider or Nylas throttled the request. If a provider throttles a request and says how long to wait, the &#x60;Retry-After&#x60; header gives that number of seconds. When the header is missing, retry with exponential backoff. See [429 rate limit errors by provider](/docs/api/errors/400-response/#429-rate-limit-errors-by-provider). |  * Retry-After - The number of seconds to wait before retrying, rounded up. Present only when the provider, or Nylas for an Agent Account send, said how long to wait. <br>  |
**504** | Provider Failure |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

