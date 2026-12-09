# UpdateAppLevelTemplateRequest


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**body** | **str** | The body content of the template, in HTML format. | [optional] 
**engine** | **str** | The templating engine to use. | [optional] 
**name** | **str** | The name of the template. | [optional] 
**subject** | **str** | The subject line of the template. | [optional] 

## Example

```python
from nylas_python_sdk.models.update_app_level_template_request import UpdateAppLevelTemplateRequest

# TODO update the JSON string below
json = "{}"
# create an instance of UpdateAppLevelTemplateRequest from a JSON string
update_app_level_template_request_instance = UpdateAppLevelTemplateRequest.from_json(json)
# print the JSON string representation of the object
print(UpdateAppLevelTemplateRequest.to_json())

# convert the object into a dict
update_app_level_template_request_dict = update_app_level_template_request_instance.to_dict()
# create an instance of UpdateAppLevelTemplateRequest from a dict
update_app_level_template_request_from_dict = UpdateAppLevelTemplateRequest.from_dict(update_app_level_template_request_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


