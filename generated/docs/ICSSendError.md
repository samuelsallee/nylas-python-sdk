# ICSSendError


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**send_ics_error** | [**ICSSendErrorSendIcsError**](ICSSendErrorSendIcsError.md) |  | [optional] 

## Example

```python
from nylas_python_sdk.models.ics_send_error import ICSSendError

# TODO update the JSON string below
json = "{}"
# create an instance of ICSSendError from a JSON string
ics_send_error_instance = ICSSendError.from_json(json)
# print the JSON string representation of the object
print(ICSSendError.to_json())

# convert the object into a dict
ics_send_error_dict = ics_send_error_instance.to_dict()
# create an instance of ICSSendError from a dict
ics_send_error_from_dict = ICSSendError.from_dict(ics_send_error_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


