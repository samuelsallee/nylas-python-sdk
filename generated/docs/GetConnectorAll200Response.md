# GetConnectorAll200Response


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**request_id** | **str** | ID of the request. | [optional] 
**data** | [**List[ConnectorObject]**](ConnectorObject.md) |  | [optional] 

## Example

```python
from nylas_python_sdk.models.get_connector_all200_response import GetConnectorAll200Response

# TODO update the JSON string below
json = "{}"
# create an instance of GetConnectorAll200Response from a JSON string
get_connector_all200_response_instance = GetConnectorAll200Response.from_json(json)
# print the JSON string representation of the object
print(GetConnectorAll200Response.to_json())

# convert the object into a dict
get_connector_all200_response_dict = get_connector_all200_response_instance.to_dict()
# create an instance of GetConnectorAll200Response from a dict
get_connector_all200_response_from_dict = GetConnectorAll200Response.from_dict(get_connector_all200_response_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


