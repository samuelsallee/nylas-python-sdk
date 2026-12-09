# SendTestEventInput


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**trigger_type** | **str** | Select the type of event that will trigger the webhook. See the [notification schemas](/docs/reference/notifications/) for details about each trigger type.  See the [Grants](/docs/reference/api/manage-grants/), [Calendar](/docs/reference/api/calendar/), [Events](/docs/reference/api/events/), and [Messages](/docs/reference/api/messages/) references for information on how to trigger each event type.  You can test &#x60;message.created.truncated&#x60; and &#x60;message.updated.truncated&#x60; notifications using this endpoint. For more information, see [Truncated webhooks](/docs/v3/notifications/#truncated-webhooks). | 
**webhook_url** | **str** | The URL to send webhooks to. | 

## Example

```python
from nylas_python_sdk.models.send_test_event_input import SendTestEventInput

# TODO update the JSON string below
json = "{}"
# create an instance of SendTestEventInput from a JSON string
send_test_event_input_instance = SendTestEventInput.from_json(json)
# print the JSON string representation of the object
print(SendTestEventInput.to_json())

# convert the object into a dict
send_test_event_input_dict = send_test_event_input_instance.to_dict()
# create an instance of SendTestEventInput from a dict
send_test_event_input_from_dict = SendTestEventInput.from_dict(send_test_event_input_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


