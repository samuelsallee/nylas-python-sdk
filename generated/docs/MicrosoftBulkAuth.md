# MicrosoftBulkAuth

Create a grant via Microsoft admin-consent App Permissions.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**provider** | **str** | The user&#39;s OAuth provider. | 
**settings** | [**MicrosoftBulkAuthSettings**](MicrosoftBulkAuthSettings.md) |  | 

## Example

```python
from nylas_python_sdk.models.microsoft_bulk_auth import MicrosoftBulkAuth

# TODO update the JSON string below
json = "{}"
# create an instance of MicrosoftBulkAuth from a JSON string
microsoft_bulk_auth_instance = MicrosoftBulkAuth.from_json(json)
# print the JSON string representation of the object
print(MicrosoftBulkAuth.to_json())

# convert the object into a dict
microsoft_bulk_auth_dict = microsoft_bulk_auth_instance.to_dict()
# create an instance of MicrosoftBulkAuth from a dict
microsoft_bulk_auth_from_dict = MicrosoftBulkAuth.from_dict(microsoft_bulk_auth_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


