# InfoOauth2Token200ResponseData


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**iss** | **str** | Token&#39;s issuer | [optional] 
**aud** | **str** | Token&#39;s audience | [optional] 
**sub** | **str** | Token&#39;s subject | [optional] 
**email** | **str** | Email of grant&#39;s user token belongs to | [optional] 
**iat** | **int** | Token issued at | [optional] 
**exp** | **int** | Token expires at | [optional] 
**at_hash** | **str** | The access token hash. Returned when you pass an &#x60;id_token&#x60;. | [optional] 
**email_verified** | **bool** | Whether the email address is verified. Returned when you pass an &#x60;id_token&#x60; that includes it. | [optional] 
**name** | **str** | The user&#39;s full name. Returned when you pass an &#x60;id_token&#x60; that includes it. | [optional] 
**given_name** | **str** | The user&#39;s given name. Returned when you pass an &#x60;id_token&#x60; that includes it. | [optional] 
**family_name** | **str** | The user&#39;s family name. Returned when you pass an &#x60;id_token&#x60; that includes it. | [optional] 
**picture** | **str** | The URL of the user&#39;s profile picture. Returned when you pass an &#x60;id_token&#x60; that includes it. | [optional] 
**locale** | **str** | The user&#39;s locale. Returned when you pass an &#x60;id_token&#x60; that includes it. | [optional] 

## Example

```python
from nylas_python_sdk.models.info_oauth2_token200_response_data import InfoOauth2Token200ResponseData

# TODO update the JSON string below
json = "{}"
# create an instance of InfoOauth2Token200ResponseData from a JSON string
info_oauth2_token200_response_data_instance = InfoOauth2Token200ResponseData.from_json(json)
# print the JSON string representation of the object
print(InfoOauth2Token200ResponseData.to_json())

# convert the object into a dict
info_oauth2_token200_response_data_dict = info_oauth2_token200_response_data_instance.to_dict()
# create an instance of InfoOauth2Token200ResponseData from a dict
info_oauth2_token200_response_data_from_dict = InfoOauth2Token200ResponseData.from_dict(info_oauth2_token200_response_data_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


