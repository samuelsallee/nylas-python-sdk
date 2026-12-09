# UpdateConnectorByProviderRequest


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**settings** | **str** | Oauth provider credentials and settings | [optional] 
**scope** | **List[str]** | Oauth \&quot;scope\&quot; parameter | [optional] 
**active_credential_id** | **str** | (Optional) The ID of the \&quot;default\&quot; credential record of this Connector. This credential will be used as a default for communication with the provider. | [optional] 

## Example

```python
from nylas_python_sdk.models.update_connector_by_provider_request import UpdateConnectorByProviderRequest

# TODO update the JSON string below
json = "{}"
# create an instance of UpdateConnectorByProviderRequest from a JSON string
update_connector_by_provider_request_instance = UpdateConnectorByProviderRequest.from_json(json)
# print the JSON string representation of the object
print(UpdateConnectorByProviderRequest.to_json())

# convert the object into a dict
update_connector_by_provider_request_dict = update_connector_by_provider_request_instance.to_dict()
# create an instance of UpdateConnectorByProviderRequest from a dict
update_connector_by_provider_request_from_dict = UpdateConnectorByProviderRequest.from_dict(update_connector_by_provider_request_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


