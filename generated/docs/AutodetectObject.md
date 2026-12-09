# AutodetectObject


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**provider** | **str** | Provider detected. | [optional] 
**type** | **str** | Provider type. Returned only when IMAP detected displays the IMAP provider. | [optional] 
**email_address** | **str** | Email provided for autodetection. | 
**imap_host_suggestions** | **List[str]** | Suggested IMAP hosts. Returned only for IMAP-based providers. | [optional] 
**imap_port_suggestions** | **List[int]** | Suggested IMAP ports. Returned only for IMAP-based providers. | [optional] 
**smtp_host_suggestions** | **List[str]** | Suggested SMTP hosts. Returned only for IMAP-based providers. | [optional] 
**smtp_port_suggestions** | **List[int]** | Suggested SMTP ports. Returned only for IMAP-based providers. | [optional] 
**detected** | **bool** | Whether Nylas detected a provider for the given email address. | 

## Example

```python
from nylas_python_sdk.models.autodetect_object import AutodetectObject

# TODO update the JSON string below
json = "{}"
# create an instance of AutodetectObject from a JSON string
autodetect_object_instance = AutodetectObject.from_json(json)
# print the JSON string representation of the object
print(AutodetectObject.to_json())

# convert the object into a dict
autodetect_object_dict = autodetect_object_instance.to_dict()
# create an instance of AutodetectObject from a dict
autodetect_object_from_dict = AutodetectObject.from_dict(autodetect_object_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


