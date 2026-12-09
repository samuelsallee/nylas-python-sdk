# ConnectorObject


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**provider** | **str** | Provider type | 
**settings** | **str** | Optional settings from provider | [optional] 
**scope** | **List[str]** | (Not used for Zoom connectors.) Optional default scopes for the connector. For Zoom, configure scopes directly on your Zoom OAuth app. See [Zoom granular scopes](https://developers.zoom.us/docs/integrations/oauth-scopes-granular/). | [optional] 
**active_credential_id** | **str** | The ID of the \&quot;default\&quot; credential record of this Connector. This credential will be used as a default for communication with the provider. | [optional] 
**created_at** | **int** | When the connector was created, in seconds using the Unix timestamp format. | [optional] [readonly] 
**updated_at** | **int** | When the connector was last updated, in seconds using the Unix timestamp format. | [optional] [readonly] 

## Example

```python
from nylas_python_sdk.models.connector_object import ConnectorObject

# TODO update the JSON string below
json = "{}"
# create an instance of ConnectorObject from a JSON string
connector_object_instance = ConnectorObject.from_json(json)
# print the JSON string representation of the object
print(ConnectorObject.to_json())

# convert the object into a dict
connector_object_dict = connector_object_instance.to_dict()
# create an instance of ConnectorObject from a dict
connector_object_from_dict = ConnectorObject.from_dict(connector_object_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


