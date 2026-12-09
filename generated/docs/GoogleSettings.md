# GoogleSettings

Google Cloud provider auth app credentials and settings.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**client_id** | **str** | The Google Cloud app&#39;s client ID. | 
**client_secret** | **str** | The Google Cloud app&#39;s client secret. | 
**topic_name** | **str** | Google Pub/Sub topic name. Required if using Email webhooks. | [optional] 

## Example

```python
from nylas_python_sdk.models.google_settings import GoogleSettings

# TODO update the JSON string below
json = "{}"
# create an instance of GoogleSettings from a JSON string
google_settings_instance = GoogleSettings.from_json(json)
# print the JSON string representation of the object
print(GoogleSettings.to_json())

# convert the object into a dict
google_settings_dict = google_settings_instance.to_dict()
# create an instance of GoogleSettings from a dict
google_settings_from_dict = GoogleSettings.from_dict(google_settings_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


