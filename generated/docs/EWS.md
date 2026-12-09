# EWS

EWS connector for Exchange on-premises servers.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**provider** | **str** | The provider type (in this case, &#x60;ews&#x60;). See [Authenticating Exchange on-premises accounts](/docs/provider-guides/exchange-on-prem/) for more information. | 
**scope** | **List[str]** | The default scopes for the connector. If omitted, Nylas uses all three EWS scopes. These scopes are overridden by scopes set on the specific grant. | [optional] 

## Example

```python
from nylas_python_sdk.models.ews import EWS

# TODO update the JSON string below
json = "{}"
# create an instance of EWS from a JSON string
ews_instance = EWS.from_json(json)
# print the JSON string representation of the object
print(EWS.to_json())

# convert the object into a dict
ews_dict = ews_instance.to_dict()
# create an instance of EWS from a dict
ews_from_dict = EWS.from_dict(ews_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


