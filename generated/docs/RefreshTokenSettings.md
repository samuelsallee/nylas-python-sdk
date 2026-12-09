# RefreshTokenSettings

A list of settings required by the provider, including the `refresh_token`.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**refresh_token** | **str** | The refresh token associated with the email account. | [optional] 

## Example

```python
from nylas_python_sdk.models.refresh_token_settings import RefreshTokenSettings

# TODO update the JSON string below
json = "{}"
# create an instance of RefreshTokenSettings from a JSON string
refresh_token_settings_instance = RefreshTokenSettings.from_json(json)
# print the JSON string representation of the object
print(RefreshTokenSettings.to_json())

# convert the object into a dict
refresh_token_settings_dict = refresh_token_settings_instance.to_dict()
# create an instance of RefreshTokenSettings from a dict
refresh_token_settings_from_dict = RefreshTokenSettings.from_dict(refresh_token_settings_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


