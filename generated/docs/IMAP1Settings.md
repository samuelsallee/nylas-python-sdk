# IMAP1Settings

A list of settings needed for Nylas to connect to the provider's IMAP server. If the provider uses a different address or credentials for SMTP (to send email), include that information separately in the SMTP fields.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**imap_username** | **str** | The user&#39;s username or email address. | [optional] 
**imap_password** | **str** | The user&#39;s email account password or app password. | [optional] 
**imap_host** | **str** | The IMAP host. If you don&#39;t define the host in the request payload, Nylas tries to auto-detect the hostname using the provided &#x60;imap_username&#x60;. If you&#39;re using a self-hosted IMAP server, you _must_ provide the hostname. | [optional] 
**imap_port** | **int** | The IMAP port number. If you don&#39;t define the port in the request payload, Nylas tries to auto-detect it using the provided &#x60;imap_username&#x60;. If you&#39;re using a self-hosted IMAP server, you _must_ provide the port number. Pass the port as a JSON number (&#x60;993&#x60;), not a string (&#x60;\&quot;993\&quot;&#x60;). | [optional] 
**smtp_host** | **str** | The SMTP host. If you don&#39;t define the host in the request payload, Nylas tries to auto-detect it using the provided &#x60;imap_username&#x60;. If you&#39;re using a self- hosted SMTP server, you _must_ provide the hostname. | [optional] 
**smtp_port** | **int** | The SMTP port number. If you don&#39;t define the port in the request payload, Nylas tries to auto-detect it using the provided &#x60;imap_username&#x60;. If you&#39;re using a self-hosted SMTP server, you _must_ provide the port number. Pass the port as a JSON number (&#x60;587&#x60;), not a string (&#x60;\&quot;587\&quot;&#x60;). | [optional] 
**smtp_username** | **str** | The user&#39;s SMTP username, if their SMTP credentials are different from their IMAP credentials. | [optional] 
**smtp_password** | **str** | The user&#39;s SMTP password, if their SMTP credentials are different from their IMAP credentials. | [optional] 

## Example

```python
from nylas_python_sdk.models.imap1_settings import IMAP1Settings

# TODO update the JSON string below
json = "{}"
# create an instance of IMAP1Settings from a JSON string
imap1_settings_instance = IMAP1Settings.from_json(json)
# print the JSON string representation of the object
print(IMAP1Settings.to_json())

# convert the object into a dict
imap1_settings_dict = imap1_settings_instance.to_dict()
# create an instance of IMAP1Settings from a dict
imap1_settings_from_dict = IMAP1Settings.from_dict(imap1_settings_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


