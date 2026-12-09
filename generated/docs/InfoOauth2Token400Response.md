# InfoOauth2Token400Response


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**request_id** | **str** | The request ID. | [optional] 
**error** | [**InfoOauth2Token400ResponseError**](InfoOauth2Token400ResponseError.md) |  | [optional] 

## Example

```python
from nylas_python_sdk.models.info_oauth2_token400_response import InfoOauth2Token400Response

# TODO update the JSON string below
json = "{}"
# create an instance of InfoOauth2Token400Response from a JSON string
info_oauth2_token400_response_instance = InfoOauth2Token400Response.from_json(json)
# print the JSON string representation of the object
print(InfoOauth2Token400Response.to_json())

# convert the object into a dict
info_oauth2_token400_response_dict = info_oauth2_token400_response_instance.to_dict()
# create an instance of InfoOauth2Token400Response from a dict
info_oauth2_token400_response_from_dict = InfoOauth2Token400Response.from_dict(info_oauth2_token400_response_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


