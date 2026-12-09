# ICSSendErrorSendIcsError

If an error occurs while sending an updated ICS file to the organizer of an event, Nylas returns an error message in this field. The event is still updated, but the ICS file is _not_ sent to the organizer.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**type** | **str** | The type of error that occurred. | [optional] 
**message** | **str** | A human-readable message with details about the error. | [optional] 

## Example

```python
from nylas_python_sdk.models.ics_send_error_send_ics_error import ICSSendErrorSendIcsError

# TODO update the JSON string below
json = "{}"
# create an instance of ICSSendErrorSendIcsError from a JSON string
ics_send_error_send_ics_error_instance = ICSSendErrorSendIcsError.from_json(json)
# print the JSON string representation of the object
print(ICSSendErrorSendIcsError.to_json())

# convert the object into a dict
ics_send_error_send_ics_error_dict = ics_send_error_send_ics_error_instance.to_dict()
# create an instance of ICSSendErrorSendIcsError from a dict
ics_send_error_send_ics_error_from_dict = ICSSendErrorSendIcsError.from_dict(ics_send_error_send_ics_error_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


