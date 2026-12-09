# InfoOauth2Token200Response


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**request_id** | **str** | ID of the request | [optional] 
**data** | [**InfoOauth2Token200ResponseData**](InfoOauth2Token200ResponseData.md) |  | [optional] 

## Example

```python
from nylas_python_sdk.models.info_oauth2_token200_response import InfoOauth2Token200Response

# TODO update the JSON string below
json = "{}"
# create an instance of InfoOauth2Token200Response from a JSON string
info_oauth2_token200_response_instance = InfoOauth2Token200Response.from_json(json)
# print the JSON string representation of the object
print(InfoOauth2Token200Response.to_json())

# convert the object into a dict
info_oauth2_token200_response_dict = info_oauth2_token200_response_instance.to_dict()
# create an instance of InfoOauth2Token200Response from a dict
info_oauth2_token200_response_from_dict = InfoOauth2Token200Response.from_dict(info_oauth2_token200_response_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


