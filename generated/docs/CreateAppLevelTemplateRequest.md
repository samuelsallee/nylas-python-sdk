# CreateAppLevelTemplateRequest


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**body** | **str** | The body content of the template, in HTML format. | 
**engine** | **str** | The templating engine to use. | [optional] [default to 'mustache']
**name** | **str** | The name of the template. | 
**subject** | **str** | The subject line of the template. | 

## Example

```python
from nylas_python_sdk.models.create_app_level_template_request import CreateAppLevelTemplateRequest

# TODO update the JSON string below
json = "{}"
# create an instance of CreateAppLevelTemplateRequest from a JSON string
create_app_level_template_request_instance = CreateAppLevelTemplateRequest.from_json(json)
# print the JSON string representation of the object
print(CreateAppLevelTemplateRequest.to_json())

# convert the object into a dict
create_app_level_template_request_dict = create_app_level_template_request_instance.to_dict()
# create an instance of CreateAppLevelTemplateRequest from a dict
create_app_level_template_request_from_dict = CreateAppLevelTemplateRequest.from_dict(create_app_level_template_request_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


