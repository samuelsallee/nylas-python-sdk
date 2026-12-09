# Microsoft

Microsoft connector. Requires Azure OAuth app credentials.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**provider** | **str** | The provider type. For Microsoft providers, set to &#x60;microsoft&#x60;. | 
**settings** | [**MicrosoftSettings**](MicrosoftSettings.md) |  | [optional] 
**scope** | **List[str]** | Set the default scopes for each connector. Scopes set on individual grants override these scopes. For Microsoft Graph connectors, the Nylas API accepts both the full URI version of a scope name (for example, &#x60;https://graph.microsoft.com/Calendars.Read&#x60;), as well as the short form (for example, &#x60;Calendars.Read&#x60;). | [optional] 

## Example

```python
from nylas_python_sdk.models.microsoft import Microsoft

# TODO update the JSON string below
json = "{}"
# create an instance of Microsoft from a JSON string
microsoft_instance = Microsoft.from_json(json)
# print the JSON string representation of the object
print(Microsoft.to_json())

# convert the object into a dict
microsoft_dict = microsoft_instance.to_dict()
# create an instance of Microsoft from a dict
microsoft_from_dict = Microsoft.from_dict(microsoft_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


