# YahooSettings

Yahoo provider credentials.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**client_id** | **str** | The Yahoo app&#39;s client ID. | 
**client_secret** | **str** | The Yahoo app&#39;s client secret. | 

## Example

```python
from nylas_python_sdk.models.yahoo_settings import YahooSettings

# TODO update the JSON string below
json = "{}"
# create an instance of YahooSettings from a JSON string
yahoo_settings_instance = YahooSettings.from_json(json)
# print the JSON string representation of the object
print(YahooSettings.to_json())

# convert the object into a dict
yahoo_settings_dict = yahoo_settings_instance.to_dict()
# create an instance of YahooSettings from a dict
yahoo_settings_from_dict = YahooSettings.from_dict(yahoo_settings_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


