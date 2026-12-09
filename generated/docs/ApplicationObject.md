# ApplicationObject


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**application_id** | **str** | Application ID | [optional] [readonly] 
**organization_id** | **str** | ID of organization | [optional] [readonly] 
**region** | **str** | Region identifier | [optional] [readonly] 
**environment** | **str** | Environment identifier | [optional] [readonly] 
**default_workspace_id** | **str** | The ID of the application&#39;s default [workspace](/docs/reference/api/workspaces/), if one exists. Nylas manages this value, and ignores it in create and update requests. | [optional] [readonly] 
**v2_application_id** | **str** | Linked v2 Application ID | [optional] 
**branding** | [**ApplicationObjectBranding**](ApplicationObjectBranding.md) |  | [optional] 
**hosted_authentication** | [**ApplicationObjectHostedAuthentication**](ApplicationObjectHostedAuthentication.md) |  | [optional] 
**idp_settings** | [**ApplicationObjectIdpSettings**](ApplicationObjectIdpSettings.md) |  | [optional] 
**created_at** | **int** | When the application was created, in seconds using the Unix timestamp format. | [optional] [readonly] 
**updated_at** | **int** | When the application was last updated, in seconds using the Unix timestamp format. | [optional] [readonly] 
**callback_uris** | [**List[ApplicationObjectCallbackUrisInner]**](ApplicationObjectCallbackUrisInner.md) | A list of your application&#39;s callback URIs. | [optional] [readonly] 

## Example

```python
from nylas_python_sdk.models.application_object import ApplicationObject

# TODO update the JSON string below
json = "{}"
# create an instance of ApplicationObject from a JSON string
application_object_instance = ApplicationObject.from_json(json)
# print the JSON string representation of the object
print(ApplicationObject.to_json())

# convert the object into a dict
application_object_dict = application_object_instance.to_dict()
# create an instance of ApplicationObject from a dict
application_object_from_dict = ApplicationObject.from_dict(application_object_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


