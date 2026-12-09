# IMAP

IMAP connector for generic IMAP/SMTP mail servers.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**provider** | **str** | The provider type, in this case &#x60;imap&#x60;. See [Using IMAP accounts and data](/docs/provider-guides/imap/) for more information. | 

## Example

```python
from nylas_python_sdk.models.imap import IMAP

# TODO update the JSON string below
json = "{}"
# create an instance of IMAP from a JSON string
imap_instance = IMAP.from_json(json)
# print the JSON string representation of the object
print(IMAP.to_json())

# convert the object into a dict
imap_dict = imap_instance.to_dict()
# create an instance of IMAP from a dict
imap_from_dict = IMAP.from_dict(imap_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


