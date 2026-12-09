# CreateConnectorRequest


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**provider** | **str** | The provider type (in this case, &#x60;nylas&#x60;). | 
**settings** | [**YahooSettings**](YahooSettings.md) |  | [optional] 
**scope** | **List[str]** | Set the default scopes for each connector. These scopes are overridden by scopes set on the specific grant. | [optional] 

## Example

```python
from nylas_python_sdk.models.create_connector_request import CreateConnectorRequest

# TODO update the JSON string below
json = "{}"
# create an instance of CreateConnectorRequest from a JSON string
create_connector_request_instance = CreateConnectorRequest.from_json(json)
# print the JSON string representation of the object
print(CreateConnectorRequest.to_json())

# convert the object into a dict
create_connector_request_dict = create_connector_request_instance.to_dict()
# create an instance of CreateConnectorRequest from a dict
create_connector_request_from_dict = CreateConnectorRequest.from_dict(create_connector_request_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


