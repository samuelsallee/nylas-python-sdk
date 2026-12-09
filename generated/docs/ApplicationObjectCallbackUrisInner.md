# ApplicationObjectCallbackUrisInner


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**platform** | **str** | Platform identifier | [optional] 
**id** | **str** | The callback URI ID. This must be a universally unique ID (UUID). | [optional] 
**url** | **str** | Your project&#39;s callback URI. This can be HTTPS or a deeplink (for example, &#x60;&lt;package/bundle-name&gt;://&lt;deeplink&gt;&#x60;).  Nylas accepts HTTP for localhost development _only_. Otherwise, you must use HTTPS. | [optional] 
**settings** | [**AndroidCallbackwSettingsSettings**](AndroidCallbackwSettingsSettings.md) |  | [optional] 

## Example

```python
from nylas_python_sdk.models.application_object_callback_uris_inner import ApplicationObjectCallbackUrisInner

# TODO update the JSON string below
json = "{}"
# create an instance of ApplicationObjectCallbackUrisInner from a JSON string
application_object_callback_uris_inner_instance = ApplicationObjectCallbackUrisInner.from_json(json)
# print the JSON string representation of the object
print(ApplicationObjectCallbackUrisInner.to_json())

# convert the object into a dict
application_object_callback_uris_inner_dict = application_object_callback_uris_inner_instance.to_dict()
# create an instance of ApplicationObjectCallbackUrisInner from a dict
application_object_callback_uris_inner_from_dict = ApplicationObjectCallbackUrisInner.from_dict(application_object_callback_uris_inner_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


