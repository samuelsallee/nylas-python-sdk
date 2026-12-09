# ConnectorOverride

Override the default connector with another auth app.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**name** | **str** | The name of the credential. Must be unique. | 
**credential_type** | **str** | The type of the credential. Set this value to &#x60;connector&#x60; if you have multiple provider auth applications for a single provider and need to create an override credential.  &lt;/br&gt;&lt;/br&gt; For example, if you have two Google provider auth apps, the Google connector for each application can only connect to one of those Google auth apps by default. You can set up a connector override credential, however, then specify that credential ID in authentication requests so that the request goes through the Google connector, but goes to the non-default Google auth app. | 
**credential_data** | **str** | An object that contains special information that must be included in the credential. This information is securely encrypted and stored, and isn&#39;t visible to users.  You must include data such as the &#x60;client_id&#x60; and &#x60;client_secret&#x60; for the provider auth application. | 

## Example

```python
from nylas_python_sdk.models.connector_override import ConnectorOverride

# TODO update the JSON string below
json = "{}"
# create an instance of ConnectorOverride from a JSON string
connector_override_instance = ConnectorOverride.from_json(json)
# print the JSON string representation of the object
print(ConnectorOverride.to_json())

# convert the object into a dict
connector_override_dict = connector_override_instance.to_dict()
# create an instance of ConnectorOverride from a dict
connector_override_from_dict = ConnectorOverride.from_dict(connector_override_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


