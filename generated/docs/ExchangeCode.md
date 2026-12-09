# ExchangeCode

Exchange an authorization code for access and refresh tokens.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**client_id** | **str** | Your Nylas application&#39;s client ID. | 
**client_secret** | **str** | Your Nylas application&#39;s API key. Required when the redirect URI uses the &#x60;web&#x60; platform. Optional for redirect URIs on other platforms, which use PKCE and send &#x60;code_verifier&#x60;. | [optional] 
**grant_type** | **str** | Supports exchanging a &#x60;code&#x60; for a token, or refreshing an access token using a &#x60;refresh_token&#x60; and &#x60;client_credentials&#x60; for issuing short-lived access based on the grant id provided. | 
**code** | **str** | The &#x60;code&#x60; from the OAuth 2.0 authorization flow. | 
**redirect_uri** | **str** | The URL that Nylas uses to redirect the user to your project after they complete the authorization flow. This should match the &#x60;callback_uri&#x60; or &#x60;redirect_uri&#x60; that you used to get the &#x60;code&#x60; during your initial [authorization request](/docs/reference/api/authentication-apis/get_oauth2_flow/). | 
**code_verifier** | **str** | The plaintext &#x60;code&#x60; verifier (&#x60;code_challenge&#x60;) that you created in your [authorization request](/docs/reference/api/authentication-apis/get_oauth2_flow/). | [optional] 

## Example

```python
from nylas_python_sdk.models.exchange_code import ExchangeCode

# TODO update the JSON string below
json = "{}"
# create an instance of ExchangeCode from a JSON string
exchange_code_instance = ExchangeCode.from_json(json)
# print the JSON string representation of the object
print(ExchangeCode.to_json())

# convert the object into a dict
exchange_code_dict = exchange_code_instance.to_dict()
# create an instance of ExchangeCode from a dict
exchange_code_from_dict = ExchangeCode.from_dict(exchange_code_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


