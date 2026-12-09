# MicrosoftBulkAuthSettings

A list of settings required by Microsoft. This sets the user's email address and the Nylas `credential_id`.  If a grant already exists for the provided email address, Nylas automatically starts the re-authentication process.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**email_address** | **str** | The user&#39;s email address. | [optional] 
**credential_id** | **str** | The ID of an existing &#x60;adminconsent&#x60; credential that Nylas can use to authenticate Microsoft App Permission grants. | [optional] 

## Example

```python
from nylas_python_sdk.models.microsoft_bulk_auth_settings import MicrosoftBulkAuthSettings

# TODO update the JSON string below
json = "{}"
# create an instance of MicrosoftBulkAuthSettings from a JSON string
microsoft_bulk_auth_settings_instance = MicrosoftBulkAuthSettings.from_json(json)
# print the JSON string representation of the object
print(MicrosoftBulkAuthSettings.to_json())

# convert the object into a dict
microsoft_bulk_auth_settings_dict = microsoft_bulk_auth_settings_instance.to_dict()
# create an instance of MicrosoftBulkAuthSettings from a dict
microsoft_bulk_auth_settings_from_dict = MicrosoftBulkAuthSettings.from_dict(microsoft_bulk_auth_settings_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


