# DestinationInputPayload


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**description** | **str** | A human-readable description of the webhook destination. | [optional] 
**trigger_types** | **List[str]** | The event that triggers the notification. See the [notification schemas](/docs/reference/notifications/) for details about each trigger type.  See the [Grants](/docs/reference/api/manage-grants/), [Calendar](/docs/reference/api/calendar/), [Events](/docs/reference/api/events/), and [Messages](/docs/reference/api/messages/) references for information on how to trigger each event type. | [optional] 
**webhook_url** | **str** | The URL to send webhooks to. The URL must use HTTPS and a public hostname. Nylas rejects IP addresses, single-label hostnames such as &#x60;localhost&#x60;, and internal hostnames such as those ending in &#x60;.internal&#x60; or &#x60;.local&#x60;.  Nylas verifies the URL by sending a &#x60;GET&#x60; request with a &#x60;challenge&#x60; query parameter. Your endpoint must respond with a &#x60;200&#x60; status and the exact value of &#x60;challenge&#x60; as the response body. | 
**notification_email_addresses** | **List[str]** | The email addresses that Nylas notifies when a webhook is down for a while. See [Failing and failed webhooks](/docs/v3/notifications/#failing-and-failed-webhooks) for details. | [optional] 
**compressed_delivery** | **bool** | If &#x60;true&#x60;, Nylas compresses notification payloads using gzip before delivering them. Nylas adds the &#x60;Content-Encoding: gzip&#x60; header to the request. Default is &#x60;false&#x60;. | [optional] [default to False]

## Example

```python
from nylas_python_sdk.models.destination_input_payload import DestinationInputPayload

# TODO update the JSON string below
json = "{}"
# create an instance of DestinationInputPayload from a JSON string
destination_input_payload_instance = DestinationInputPayload.from_json(json)
# print the JSON string representation of the object
print(DestinationInputPayload.to_json())

# convert the object into a dict
destination_input_payload_dict = destination_input_payload_instance.to_dict()
# create an instance of DestinationInputPayload from a dict
destination_input_payload_from_dict = DestinationInputPayload.from_dict(destination_input_payload_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


