# ApplicationObjectIdpSettings

The application's identity provider (IdP) settings.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**origins** | **str** | A comma-separated list of origins. | [optional] 
**issuers** | **str** | A comma-separated list of issuers. | [optional] 

## Example

```python
from nylas_python_sdk.models.application_object_idp_settings import ApplicationObjectIdpSettings

# TODO update the JSON string below
json = "{}"
# create an instance of ApplicationObjectIdpSettings from a JSON string
application_object_idp_settings_instance = ApplicationObjectIdpSettings.from_json(json)
# print the JSON string representation of the object
print(ApplicationObjectIdpSettings.to_json())

# convert the object into a dict
application_object_idp_settings_dict = application_object_idp_settings_instance.to_dict()
# create an instance of ApplicationObjectIdpSettings from a dict
application_object_idp_settings_from_dict = ApplicationObjectIdpSettings.from_dict(application_object_idp_settings_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


