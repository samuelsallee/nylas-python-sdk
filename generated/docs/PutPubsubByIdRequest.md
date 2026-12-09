# PutPubsubByIdRequest


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**description** | **str** | A human-readable description of the Pub/Sub channel. | [optional] 
**trigger_types** | **List[str]** | The event that triggers the notification. See the [notification schemas](/docs/reference/notifications/) for details about each trigger type.  See the [Grants](/docs/reference/api/manage-grants/), [Calendar](/docs/reference/api/calendar/), [Events](/docs/reference/api/events/), and [Messages](/docs/reference/api/messages/) references for information on how to trigger each event type. | [optional] 
**topic** | **str** | The Google Pub/Sub topic that Nylas sends notifications to. | [optional] 
**status** | **str** | The new status of the channel. Use this to restart a channel that you manually paused, or that was automatically paused due to deliverability issues. | [optional] 
**notification_email_addresses** | **List[str]** | The email addresses that Nylas notifies if there are errors or deliverability problems. See the [rate limit documentation](/docs/dev-guide/best-practices/rate-limits/) for details. | [optional] 
**compressed_delivery** | **bool** | If &#x60;true&#x60;, Nylas compresses notification payloads using gzip before delivering them. Nylas adds a &#x60;content_encoding: gzip&#x60; message attribute to the Pub/Sub message. | [optional] 

## Example

```python
from nylas_python_sdk.models.put_pubsub_by_id_request import PutPubsubByIdRequest

# TODO update the JSON string below
json = "{}"
# create an instance of PutPubsubByIdRequest from a JSON string
put_pubsub_by_id_request_instance = PutPubsubByIdRequest.from_json(json)
# print the JSON string representation of the object
print(PutPubsubByIdRequest.to_json())

# convert the object into a dict
put_pubsub_by_id_request_dict = put_pubsub_by_id_request_instance.to_dict()
# create an instance of PutPubsubByIdRequest from a dict
put_pubsub_by_id_request_from_dict = PutPubsubByIdRequest.from_dict(put_pubsub_by_id_request_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


