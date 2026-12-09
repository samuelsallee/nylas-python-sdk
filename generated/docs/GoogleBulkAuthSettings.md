# GoogleBulkAuthSettings

A list of settings required by Google. This sets the user's email address and the Nylas `credential_id`.  If a grant already exists for the provided email address, Nylas automatically starts the re-authentication process.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**email_address** | **str** | The user&#39;s email address. | [optional] 
**credential_id** | **str** | The ID of an existing &#x60;serviceaccount&#x60; credential that Nylas can use to authenticate Google Service Account grants. | [optional] 
**scopes** | **List[str]** | A list of scopes for the grant. | [optional] 

## Example

```python
from nylas_python_sdk.models.google_bulk_auth_settings import GoogleBulkAuthSettings

# TODO update the JSON string below
json = "{}"
# create an instance of GoogleBulkAuthSettings from a JSON string
google_bulk_auth_settings_instance = GoogleBulkAuthSettings.from_json(json)
# print the JSON string representation of the object
print(GoogleBulkAuthSettings.to_json())

# convert the object into a dict
google_bulk_auth_settings_dict = google_bulk_auth_settings_instance.to_dict()
# create an instance of GoogleBulkAuthSettings from a dict
google_bulk_auth_settings_from_dict = GoogleBulkAuthSettings.from_dict(google_bulk_auth_settings_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


