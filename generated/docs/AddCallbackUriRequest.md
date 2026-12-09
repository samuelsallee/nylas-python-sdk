# AddCallbackUriRequest


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**platform** | **str** | Platform identifier | [optional] 
**id** | **str** | The callback URI ID. This must be a universally unique ID (UUID). | [optional] 
**url** | **str** | Your project&#39;s callback URI. This can be HTTPS or a deeplink (for example, &#x60;&lt;package/bundle-name&gt;://&lt;deeplink&gt;&#x60;).  Nylas accepts HTTP for localhost development _only_. Otherwise, you must use HTTPS. | 
**settings** | [**AndroidCallbackwSettingsSettings**](AndroidCallbackwSettingsSettings.md) |  | [optional] 

## Example

```python
from nylas_python_sdk.models.add_callback_uri_request import AddCallbackUriRequest

# TODO update the JSON string below
json = "{}"
# create an instance of AddCallbackUriRequest from a JSON string
add_callback_uri_request_instance = AddCallbackUriRequest.from_json(json)
# print the JSON string representation of the object
print(AddCallbackUriRequest.to_json())

# convert the object into a dict
add_callback_uri_request_dict = add_callback_uri_request_instance.to_dict()
# create an instance of AddCallbackUriRequest from a dict
add_callback_uri_request_from_dict = AddCallbackUriRequest.from_dict(add_callback_uri_request_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


