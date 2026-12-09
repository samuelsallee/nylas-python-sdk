# ApplicationObjectBranding


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**name** | **str** | Name of the application | [optional] 
**icon_url** | **str** | URL points to application icon. | [optional] 
**website_url** | **str** | Application / publisher website URL | [optional] 
**description** | **str** | Description of the application. | [optional] 

## Example

```python
from nylas_python_sdk.models.application_object_branding import ApplicationObjectBranding

# TODO update the JSON string below
json = "{}"
# create an instance of ApplicationObjectBranding from a JSON string
application_object_branding_instance = ApplicationObjectBranding.from_json(json)
# print the JSON string representation of the object
print(ApplicationObjectBranding.to_json())

# convert the object into a dict
application_object_branding_dict = application_object_branding_instance.to_dict()
# create an instance of ApplicationObjectBranding from a dict
application_object_branding_from_dict = ApplicationObjectBranding.from_dict(application_object_branding_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


