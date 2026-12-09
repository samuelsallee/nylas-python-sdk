# RefreshAccessToken

Use a refresh token to issue a new access token.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**client_id** | **str** | Your Nylas application&#39;s client ID. | 
**client_secret** | **str** | Your Nylas application&#39;s API key. Required when the grant was authenticated with a redirect URI that uses the &#x60;web&#x60; platform. Optional for redirect URIs on other platforms. | [optional] 
**grant_type** | **str** | Supports exchanging a &#x60;code&#x60; for a token, or refreshing an access token using a &#x60;refresh_token&#x60; and &#x60;client_credentials&#x60; for issuing short-lived access based on the grant id provided. | 
**refresh_token** | **str** | Required to refresh or request a short-lived access token. | 

## Example

```python
from nylas_python_sdk.models.refresh_access_token import RefreshAccessToken

# TODO update the JSON string below
json = "{}"
# create an instance of RefreshAccessToken from a JSON string
refresh_access_token_instance = RefreshAccessToken.from_json(json)
# print the JSON string representation of the object
print(RefreshAccessToken.to_json())

# convert the object into a dict
refresh_access_token_dict = refresh_access_token_instance.to_dict()
# create an instance of RefreshAccessToken from a dict
refresh_access_token_from_dict = RefreshAccessToken.from_dict(refresh_access_token_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


