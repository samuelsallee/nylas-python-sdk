# nylas_python_sdk.SendAlertsApi

All URIs are relative to *https://api.us.nylas.com*

Method | HTTP request | Description
------------- | ------------- | -------------
[**create_send_alert_rule**](SendAlertsApi.md#create_send_alert_rule) | **POST** /v3/alerts/send | Create an alert rule
[**delete_send_alert_rule**](SendAlertsApi.md#delete_send_alert_rule) | **DELETE** /v3/alerts/send/{rule_id} | Delete an alert rule
[**get_send_alert_rule**](SendAlertsApi.md#get_send_alert_rule) | **GET** /v3/alerts/send/{rule_id} | Return an alert rule
[**list_send_alert_rules**](SendAlertsApi.md#list_send_alert_rules) | **GET** /v3/alerts/send | List alert rules
[**update_send_alert_rule**](SendAlertsApi.md#update_send_alert_rule) | **PUT** /v3/alerts/send/{rule_id} | Update an alert rule


# **create_send_alert_rule**
> CreateSendAlertRule201Response create_send_alert_rule(alert_rule_request)

**Synchronous variant:** `create_send_alert_rule_sync(...)` — same parameters and return type, but blocks until completion instead of requiring `await`.

Create an alert rule

Creates a rule that watches the bounce, complaint, or delivery rate of each of your sending
domains. Nylas checks every rule every 5 minutes. When a domain's rate over the last
`window_hours` crosses the threshold, Nylas sends an
[`alert.triggered`](/docs/reference/notifications/send-alerts/alert-triggered/) notification. Subscribe
to that trigger with a webhook to receive it. Rules cover Agent Account and Transactional send
messages only.

### Example

* Bearer (NYLAS_API_KEY) Authentication (NYLAS_API_KEY):

```python
import nylas_python_sdk
from nylas_python_sdk.models.alert_rule_request import AlertRuleRequest
from nylas_python_sdk.models.create_send_alert_rule201_response import CreateSendAlertRule201Response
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
    api_instance = nylas_python_sdk.SendAlertsApi(api_client)
    alert_rule_request = {"metric":"bounce_rate","threshold":5,"window_hours":1,"min_volume":50} # AlertRuleRequest | 

    try:
        # Create an alert rule
        api_response = await api_instance.create_send_alert_rule(alert_rule_request)
        print("The response of SendAlertsApi->create_send_alert_rule:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling SendAlertsApi->create_send_alert_rule: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **alert_rule_request** | [**AlertRuleRequest**](AlertRuleRequest.md)|  | 

### Return type

[**CreateSendAlertRule201Response**](CreateSendAlertRule201Response.md)

### Authorization

[NYLAS_API_KEY](../README.md#NYLAS_API_KEY)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**201** | Created. Returns the new alert rule. |  -  |
**400** | Bad request. The request body isn&#39;t valid, or your application already has 20 alert rules. |  -  |
**401** | Unauthorized. The request has no valid API key. |  -  |
**403** | Forbidden. The request used a grant access token, or an API key that doesn&#39;t have the required permission. These endpoints need your application&#39;s API key. |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **delete_send_alert_rule**
> InlineObject39 delete_send_alert_rule(rule_id)

**Synchronous variant:** `delete_send_alert_rule_sync(...)` — same parameters and return type, but blocks until completion instead of requiring `await`.

Delete an alert rule

Deletes the specified alert rule. Nylas stops checking it right away.

### Example

* Bearer (NYLAS_API_KEY) Authentication (NYLAS_API_KEY):

```python
import nylas_python_sdk
from nylas_python_sdk.models.inline_object39 import InlineObject39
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
    api_instance = nylas_python_sdk.SendAlertsApi(api_client)
    rule_id = UUID('8069c06e-a4c0-4bfa-9535-0f286575cc0e') # UUID | The ID of the alert rule.

    try:
        # Delete an alert rule
        api_response = await api_instance.delete_send_alert_rule(rule_id)
        print("The response of SendAlertsApi->delete_send_alert_rule:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling SendAlertsApi->delete_send_alert_rule: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **rule_id** | **UUID**| The ID of the alert rule. | 

### Return type

[**InlineObject39**](InlineObject39.md)

### Authorization

[NYLAS_API_KEY](../README.md#NYLAS_API_KEY)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | Success: Object deleted |  -  |
**401** | Unauthorized. The request has no valid API key. |  -  |
**403** | Forbidden. The request used a grant access token, or an API key that doesn&#39;t have the required permission. These endpoints need your application&#39;s API key. |  -  |
**404** | Not found. Your application has no alert rule with this ID. |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **get_send_alert_rule**
> CreateSendAlertRule201Response get_send_alert_rule(rule_id)

**Synchronous variant:** `get_send_alert_rule_sync(...)` — same parameters and return type, but blocks until completion instead of requiring `await`.

Return an alert rule

Returns the specified alert rule.

### Example

* Bearer (NYLAS_API_KEY) Authentication (NYLAS_API_KEY):

```python
import nylas_python_sdk
from nylas_python_sdk.models.create_send_alert_rule201_response import CreateSendAlertRule201Response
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
    api_instance = nylas_python_sdk.SendAlertsApi(api_client)
    rule_id = UUID('8069c06e-a4c0-4bfa-9535-0f286575cc0e') # UUID | The ID of the alert rule.

    try:
        # Return an alert rule
        api_response = await api_instance.get_send_alert_rule(rule_id)
        print("The response of SendAlertsApi->get_send_alert_rule:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling SendAlertsApi->get_send_alert_rule: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **rule_id** | **UUID**| The ID of the alert rule. | 

### Return type

[**CreateSendAlertRule201Response**](CreateSendAlertRule201Response.md)

### Authorization

[NYLAS_API_KEY](../README.md#NYLAS_API_KEY)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | Success. Returns the alert rule. |  -  |
**401** | Unauthorized. The request has no valid API key. |  -  |
**403** | Forbidden. The request used a grant access token, or an API key that doesn&#39;t have the required permission. These endpoints need your application&#39;s API key. |  -  |
**404** | Not found. Your application has no alert rule with this ID. |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **list_send_alert_rules**
> ListSendAlertRules200Response list_send_alert_rules()

**Synchronous variant:** `list_send_alert_rules_sync(...)` — same parameters and return type, but blocks until completion instead of requiring `await`.

List alert rules

Returns every alert rule in your application, oldest first. An application can have up to 20 rules.

### Example

* Bearer (NYLAS_API_KEY) Authentication (NYLAS_API_KEY):

```python
import nylas_python_sdk
from nylas_python_sdk.models.list_send_alert_rules200_response import ListSendAlertRules200Response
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
    api_instance = nylas_python_sdk.SendAlertsApi(api_client)

    try:
        # List alert rules
        api_response = await api_instance.list_send_alert_rules()
        print("The response of SendAlertsApi->list_send_alert_rules:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling SendAlertsApi->list_send_alert_rules: %s\n" % e)
```



### Parameters

This endpoint does not need any parameter.

### Return type

[**ListSendAlertRules200Response**](ListSendAlertRules200Response.md)

### Authorization

[NYLAS_API_KEY](../README.md#NYLAS_API_KEY)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | Success. Returns the alert rules. |  -  |
**401** | Unauthorized. The request has no valid API key. |  -  |
**403** | Forbidden. The request used a grant access token, or an API key that doesn&#39;t have the required permission. These endpoints need your application&#39;s API key. |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **update_send_alert_rule**
> CreateSendAlertRule201Response update_send_alert_rule(rule_id, alert_rule_request)

**Synchronous variant:** `update_send_alert_rule_sync(...)` — same parameters and return type, but blocks until completion instead of requiring `await`.

Update an alert rule

Updates the specified alert rule. Include only the fields you want to change, and at least one field. Changing a rule
starts its alerts over, so a domain that's still past the new threshold gets a new
`alert.triggered` notification.

### Example

* Bearer (NYLAS_API_KEY) Authentication (NYLAS_API_KEY):

```python
import nylas_python_sdk
from nylas_python_sdk.models.alert_rule_request import AlertRuleRequest
from nylas_python_sdk.models.create_send_alert_rule201_response import CreateSendAlertRule201Response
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
    api_instance = nylas_python_sdk.SendAlertsApi(api_client)
    rule_id = UUID('8069c06e-a4c0-4bfa-9535-0f286575cc0e') # UUID | The ID of the alert rule.
    alert_rule_request = {"threshold":3} # AlertRuleRequest | 

    try:
        # Update an alert rule
        api_response = await api_instance.update_send_alert_rule(rule_id, alert_rule_request)
        print("The response of SendAlertsApi->update_send_alert_rule:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling SendAlertsApi->update_send_alert_rule: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **rule_id** | **UUID**| The ID of the alert rule. | 
 **alert_rule_request** | [**AlertRuleRequest**](AlertRuleRequest.md)|  | 

### Return type

[**CreateSendAlertRule201Response**](CreateSendAlertRule201Response.md)

### Authorization

[NYLAS_API_KEY](../README.md#NYLAS_API_KEY)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | Success. Returns the alert rule. |  -  |
**400** | Bad request. The request body isn&#39;t valid, or your application already has 20 alert rules. |  -  |
**401** | Unauthorized. The request has no valid API key. |  -  |
**403** | Forbidden. The request used a grant access token, or an API key that doesn&#39;t have the required permission. These endpoints need your application&#39;s API key. |  -  |
**404** | Not found. Your application has no alert rule with this ID. |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

