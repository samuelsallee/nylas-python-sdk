# EWS1Settings

A list of settings required by EWS.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**email** | **str** | The user&#39;s email address. | [optional] 
**ews_username** | **str** | The user&#39;s Exchange username, formatted as an email address. | [optional] 
**ews_password** | **str** | The user&#39;s Microsoft Exchange password. | [optional] 
**ews_host** | **str** | The EWS host. If you don&#39;t define the host in the request payload, Nylas tries to auto-detect it using the provided &#x60;ews_username&#x60;. If you&#39;re using a self- hosted EWS server, you _must_ provide the hostname. | [optional] 
**ews_port** | **int** | The EWS port number. | [optional] [default to 443]

## Example

```python
from nylas_python_sdk.models.ews1_settings import EWS1Settings

# TODO update the JSON string below
json = "{}"
# create an instance of EWS1Settings from a JSON string
ews1_settings_instance = EWS1Settings.from_json(json)
# print the JSON string representation of the object
print(EWS1Settings.to_json())

# convert the object into a dict
ews1_settings_dict = ews1_settings_instance.to_dict()
# create an instance of EWS1Settings from a dict
ews1_settings_from_dict = EWS1Settings.from_dict(ews1_settings_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


