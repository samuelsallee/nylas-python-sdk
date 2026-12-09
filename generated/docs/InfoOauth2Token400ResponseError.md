# InfoOauth2Token400ResponseError


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**type** | **str** | The error type. | [optional] 
**message** | **str** | The error message. | [optional] 

## Example

```python
from nylas_python_sdk.models.info_oauth2_token400_response_error import InfoOauth2Token400ResponseError

# TODO update the JSON string below
json = "{}"
# create an instance of InfoOauth2Token400ResponseError from a JSON string
info_oauth2_token400_response_error_instance = InfoOauth2Token400ResponseError.from_json(json)
# print the JSON string representation of the object
print(InfoOauth2Token400ResponseError.to_json())

# convert the object into a dict
info_oauth2_token400_response_error_dict = info_oauth2_token400_response_error_instance.to_dict()
# create an instance of InfoOauth2Token400ResponseError from a dict
info_oauth2_token400_response_error_from_dict = InfoOauth2Token400ResponseError.from_dict(info_oauth2_token400_response_error_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


