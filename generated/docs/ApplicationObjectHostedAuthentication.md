# ApplicationObjectHostedAuthentication


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**background_image_url** | **str** | URL of the background image | [optional] 
**alignment** | **str** | Alignment of background image | [optional] 
**color_primary** | **str** | Primary color | [optional] 
**color_secondary** | **str** | Secondary color | [optional] 
**title** | **str** | Title | [optional] 
**subtitle** | **str** | Subtitle | [optional] 
**background_color** | **str** | Background color | [optional] 
**spacing** | **int** | CSS spacing attribute in px | [optional] 
**terms_of_service_url** | **str** | URL of the application&#39;s terms of service. | [optional] 
**privacy_policy_url** | **str** | URL of the application&#39;s privacy policy. | [optional] 

## Example

```python
from nylas_python_sdk.models.application_object_hosted_authentication import ApplicationObjectHostedAuthentication

# TODO update the JSON string below
json = "{}"
# create an instance of ApplicationObjectHostedAuthentication from a JSON string
application_object_hosted_authentication_instance = ApplicationObjectHostedAuthentication.from_json(json)
# print the JSON string representation of the object
print(ApplicationObjectHostedAuthentication.to_json())

# convert the object into a dict
application_object_hosted_authentication_dict = application_object_hosted_authentication_instance.to_dict()
# create an instance of ApplicationObjectHostedAuthentication from a dict
application_object_hosted_authentication_from_dict = ApplicationObjectHostedAuthentication.from_dict(application_object_hosted_authentication_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


