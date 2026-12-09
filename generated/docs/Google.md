# Google

Google connector. Requires Google Cloud OAuth app credentials.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**provider** | **str** | The provider type. For Google providers, set to &#x60;google&#x60;. | 
**settings** | [**GoogleSettings**](GoogleSettings.md) |  | [optional] 
**scope** | **List[str]** | Set the default scopes for each connector. These scopes are overridden by scopes set on the specific grant. | [optional] 

## Example

```python
from nylas_python_sdk.models.google import Google

# TODO update the JSON string below
json = "{}"
# create an instance of Google from a JSON string
google_instance = Google.from_json(json)
# print the JSON string representation of the object
print(Google.to_json())

# convert the object into a dict
google_dict = google_instance.to_dict()
# create an instance of Google from a dict
google_from_dict = Google.from_dict(google_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


