# RenderAppLevelTemplateRequest


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**strict** | **bool** | When &#x60;true&#x60;, Nylas returns an error if the template contains variables that aren&#39;t defined in the &#x60;variables&#x60; object. | [optional] [default to True]
**variables** | **Dict[str, object]** | A set of key/value pairs representing variables to substitute for values in the template. | 

## Example

```python
from nylas_python_sdk.models.render_app_level_template_request import RenderAppLevelTemplateRequest

# TODO update the JSON string below
json = "{}"
# create an instance of RenderAppLevelTemplateRequest from a JSON string
render_app_level_template_request_instance = RenderAppLevelTemplateRequest.from_json(json)
# print the JSON string representation of the object
print(RenderAppLevelTemplateRequest.to_json())

# convert the object into a dict
render_app_level_template_request_dict = render_app_level_template_request_instance.to_dict()
# create an instance of RenderAppLevelTemplateRequest from a dict
render_app_level_template_request_from_dict = RenderAppLevelTemplateRequest.from_dict(render_app_level_template_request_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


