# GetMockPayloadInput


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**trigger_type** | **str** | The event that will trigger the mock notification. See the [notification schemas](/docs/reference/notifications/) for details about each trigger type.  See the [Grants](/docs/reference/api/manage-grants/), [Calendar](/docs/reference/api/calendar/), [Events](/docs/reference/api/events/), and [Messages](/docs/reference/api/messages/) references for information on how to trigger each event type.  You can test &#x60;message.created.truncated&#x60; and &#x60;message.updated.truncated&#x60; notifications using this endpoint. For more information, see [Truncated webhooks](/docs/v3/notifications/#truncated-webhooks). | 

## Example

```python
from nylas_python_sdk.models.get_mock_payload_input import GetMockPayloadInput

# TODO update the JSON string below
json = "{}"
# create an instance of GetMockPayloadInput from a JSON string
get_mock_payload_input_instance = GetMockPayloadInput.from_json(json)
# print the JSON string representation of the object
print(GetMockPayloadInput.to_json())

# convert the object into a dict
get_mock_payload_input_dict = get_mock_payload_input_instance.to_dict()
# create an instance of GetMockPayloadInput from a dict
get_mock_payload_input_from_dict = GetMockPayloadInput.from_dict(get_mock_payload_input_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


