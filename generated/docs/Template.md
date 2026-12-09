# Template

A custom message template.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**app_id** | **str** | The ID of the Nylas application associated with the template. Returned only if the template is configured at the application level. | [optional] 
**body** | **str** | The body content of the template, in HTML format. | 
**created_at** | **int** | When the template was created, in seconds using the Unix timestamp format. | 
**engine** | **str** | The templating engine. | 
**grant_id** | **str** | The ID of the grant associated with the template. Returned only if the template is configured at the grant level. | [optional] 
**id** | **str** | The template ID. | 
**name** | **str** | The name of the template. | 
**object** | **str** | The object type identifier. | [default to 'template']
**subject** | **str** | The subject line of the template. | 
**updated_at** | **int** | When the template was last updated, in seconds using the Unix timestamp format. | 

## Example

```python
from nylas_python_sdk.models.template import Template

# TODO update the JSON string below
json = "{}"
# create an instance of Template from a JSON string
template_instance = Template.from_json(json)
# print the JSON string representation of the object
print(Template.to_json())

# convert the object into a dict
template_dict = template_instance.to_dict()
# create an instance of Template from a dict
template_from_dict = Template.from_dict(template_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


