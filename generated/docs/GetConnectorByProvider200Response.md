# GetConnectorByProvider200Response


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**request_id** | **str** | ID of the request | [optional] 
**data** | [**ConnectorObject**](ConnectorObject.md) |  | [optional] 

## Example

```python
from nylas_python_sdk.models.get_connector_by_provider200_response import GetConnectorByProvider200Response

# TODO update the JSON string below
json = "{}"
# create an instance of GetConnectorByProvider200Response from a JSON string
get_connector_by_provider200_response_instance = GetConnectorByProvider200Response.from_json(json)
# print the JSON string representation of the object
print(GetConnectorByProvider200Response.to_json())

# convert the object into a dict
get_connector_by_provider200_response_dict = get_connector_by_provider200_response_instance.to_dict()
# create an instance of GetConnectorByProvider200Response from a dict
get_connector_by_provider200_response_from_dict = GetConnectorByProvider200Response.from_dict(get_connector_by_provider200_response_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


