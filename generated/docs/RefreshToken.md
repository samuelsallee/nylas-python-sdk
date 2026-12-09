# RefreshToken

Use an OAuth refresh token to create a grant.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**provider** | **str** | The user&#39;s OAuth provider. | 
**settings** | [**RefreshTokenSettings**](RefreshTokenSettings.md) |  | 

## Example

```python
from nylas_python_sdk.models.refresh_token import RefreshToken

# TODO update the JSON string below
json = "{}"
# create an instance of RefreshToken from a JSON string
refresh_token_instance = RefreshToken.from_json(json)
# print the JSON string representation of the object
print(RefreshToken.to_json())

# convert the object into a dict
refresh_token_dict = refresh_token_instance.to_dict()
# create an instance of RefreshToken from a dict
refresh_token_from_dict = RefreshToken.from_dict(refresh_token_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


