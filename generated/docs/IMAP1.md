# IMAP1

Create an IMAP grant using username, password, and server details.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**provider** | **str** | The user&#39;s provider. | 
**settings** | [**IMAP1Settings**](IMAP1Settings.md) |  | 

## Example

```python
from nylas_python_sdk.models.imap1 import IMAP1

# TODO update the JSON string below
json = "{}"
# create an instance of IMAP1 from a JSON string
imap1_instance = IMAP1.from_json(json)
# print the JSON string representation of the object
print(IMAP1.to_json())

# convert the object into a dict
imap1_dict = imap1_instance.to_dict()
# create an instance of IMAP1 from a dict
imap1_from_dict = IMAP1.from_dict(imap1_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


