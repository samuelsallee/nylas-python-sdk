# RenderTemplateHtmlRequest


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**body** | **str** | The body content of the template, in HTML format. | 
**engine** | **str** | The templating engine to use. | [optional] [default to 'mustache']
**strict** | **bool** | When &#x60;true&#x60;, Nylas returns an error if the template contains variables that aren&#39;t defined in the &#x60;variables&#x60; object. | [optional] [default to True]
**variables** | **Dict[str, object]** | A set of key/value pairs representing variables to substitute for values in the template. | [optional] 

## Example

```python
from nylas_python_sdk.models.render_template_html_request import RenderTemplateHtmlRequest

# TODO update the JSON string below
json = "{}"
# create an instance of RenderTemplateHtmlRequest from a JSON string
render_template_html_request_instance = RenderTemplateHtmlRequest.from_json(json)
# print the JSON string representation of the object
print(RenderTemplateHtmlRequest.to_json())

# convert the object into a dict
render_template_html_request_dict = render_template_html_request_instance.to_dict()
# create an instance of RenderTemplateHtmlRequest from a dict
render_template_html_request_from_dict = RenderTemplateHtmlRequest.from_dict(render_template_html_request_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


