# Data


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**access_token** | **str** | Supports exchanging a &#x60;code&#x60; for a token, or refreshing an access token using a &#x60;refresh_token&#x60;. Omitted when the response includes &#x60;credential_id&#x60;. | [optional] 
**expires_in** | **int** | The remaining lifetime of the access token, in seconds. Omitted when the response includes &#x60;credential_id&#x60;. | [optional] [default to 3600]
**id_token** | **str** | A JSON web token (JWT) that contains identity information about a user. It&#39;s digitally signed by Nylas. Omitted when the response includes &#x60;credential_id&#x60;. | [optional] 
**email** | **str** | The email address associated with the provider token exchange. | [optional] 
**refresh_token** | **str** | Returned only if the &#x60;code&#x60; was requested using &#x60;access_type&#x3D;offline&#x60;. Omitted when the response includes &#x60;credential_id&#x60;. | [optional] 
**scope** | **str** | List of scopes associated with this token. | [optional] 
**token_type** | **str** | Currently always &#x60;Bearer&#x60;. Omitted when the response includes &#x60;credential_id&#x60;. | [optional] 
**grant_id** | **str** | The ID for the new grant. Omitted when the response includes &#x60;credential_id&#x60;. | [optional] 
**credential_id** | **str** | The ID of the connector credential record. Returned when the grant has exactly one connector credential record, for example after a Microsoft admin consent flow. In that case, the response includes &#x60;credential_id&#x60;, &#x60;email&#x60;, &#x60;scope&#x60;, and &#x60;provider&#x60;, and omits &#x60;access_token&#x60;, &#x60;refresh_token&#x60;, &#x60;grant_id&#x60;, &#x60;id_token&#x60;, &#x60;token_type&#x60;, and &#x60;expires_in&#x60;. | [optional] 
**provider** | **str** | The provider name associated with the authorized grant. Only returned during the code exchange process. | [optional] 

## Example

```python
from nylas_python_sdk.models.data import Data

# TODO update the JSON string below
json = "{}"
# create an instance of Data from a JSON string
data_instance = Data.from_json(json)
# print the JSON string representation of the object
print(Data.to_json())

# convert the object into a dict
data_dict = data_instance.to_dict()
# create an instance of Data from a dict
data_from_dict = Data.from_dict(data_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


