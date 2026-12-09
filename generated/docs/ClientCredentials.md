# ClientCredentials

Issue a short-lived access token for an existing grant.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**client_id** | **str** | Your Nylas application&#39;s client ID. | 
**client_secret** | **str** | Your Nylas application&#39;s API key. | 
**grant_type** | **str** | Supports exchanging a &#x60;code&#x60; for a token, or refreshing an access token using a &#x60;refresh_token&#x60; and &#x60;client_credentials&#x60; for issuing short-lived access based on the grant id provided. | 
**grant_id** | **str** | Required to request a short-lived access token for a specific grant. | 

## Example

```python
from nylas_python_sdk.models.client_credentials import ClientCredentials

# TODO update the JSON string below
json = "{}"
# create an instance of ClientCredentials from a JSON string
client_credentials_instance = ClientCredentials.from_json(json)
# print the JSON string representation of the object
print(ClientCredentials.to_json())

# convert the object into a dict
client_credentials_dict = client_credentials_instance.to_dict()
# create an instance of ClientCredentials from a dict
client_credentials_from_dict = ClientCredentials.from_dict(client_credentials_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


