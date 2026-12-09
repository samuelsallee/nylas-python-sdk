# PubsubInputPayload


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**description** | **str** | A human-readable description of the Pub/Sub channel. | [optional] 
**trigger_types** | **List[str]** | The event that triggers the notification. See the [notification schemas](/docs/reference/notifications/) for details about each trigger type.  See the [Grants](/docs/reference/api/manage-grants/), [Calendar](/docs/reference/api/calendar/), [Events](/docs/reference/api/events/), and [Messages](/docs/reference/api/messages/) references for information on how to trigger each event type. | [optional] 
**topic** | **str** | The Google Pub/Sub topic that Nylas sends notifications to. | 
**notification_email_addresses** | **List[str]** | The email addresses that Nylas notifies if delivery to the Pub/Sub channel fails. | [optional] 
**compressed_delivery** | **bool** | If &#x60;true&#x60;, Nylas compresses notification payloads using gzip before delivering them. Nylas adds a &#x60;content_encoding: gzip&#x60; message attribute to the Pub/Sub message. Default is &#x60;false&#x60;. | [optional] [default to False]

## Example

```python
from nylas_python_sdk.models.pubsub_input_payload import PubsubInputPayload

# TODO update the JSON string below
json = "{}"
# create an instance of PubsubInputPayload from a JSON string
pubsub_input_payload_instance = PubsubInputPayload.from_json(json)
# print the JSON string representation of the object
print(PubsubInputPayload.to_json())

# convert the object into a dict
pubsub_input_payload_dict = pubsub_input_payload_instance.to_dict()
# create an instance of PubsubInputPayload from a dict
pubsub_input_payload_from_dict = PubsubInputPayload.from_dict(pubsub_input_payload_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


