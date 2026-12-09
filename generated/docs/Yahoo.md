# Yahoo

Yahoo connector. Requires Yahoo OAuth app credentials.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**provider** | **str** | The provider type (in this case, &#x60;yahoo&#x60;). See [Authenticating Yahoo accounts](/docs/provider-guides/yahoo/) for more information. | 
**settings** | [**YahooSettings**](YahooSettings.md) |  | [optional] 
**scope** | **List[str]** | Set the default scopes for each connector. These scopes are overridden by scopes set on the specific grant. | [optional] 

## Example

```python
from nylas_python_sdk.models.yahoo import Yahoo

# TODO update the JSON string below
json = "{}"
# create an instance of Yahoo from a JSON string
yahoo_instance = Yahoo.from_json(json)
# print the JSON string representation of the object
print(Yahoo.to_json())

# convert the object into a dict
yahoo_dict = yahoo_instance.to_dict()
# create an instance of Yahoo from a dict
yahoo_from_dict = Yahoo.from_dict(yahoo_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


