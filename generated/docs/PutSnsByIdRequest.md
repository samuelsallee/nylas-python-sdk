# PutSnsByIdRequest


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**description** | **str** | A human-readable description of the Amazon SNS channel. | [optional] 
**trigger_types** | **List[str]** | The event that triggers the notification. See the [notification schemas](/docs/reference/notifications/) for details about each trigger type.  See the [Grants](/docs/reference/api/manage-grants/), [Calendar](/docs/reference/api/calendar/), [Events](/docs/reference/api/events/), and [Messages](/docs/reference/api/messages/) references for information on how to trigger each event type. | [optional] 
**topic** | **str** | The Amazon SNS topic ARN that Nylas sends notifications to. Must start with &#x60;arn:aws:sns:&#x60;. Must be a standard topic. Nylas rejects FIFO topics (ARNs that end in &#x60;.fifo&#x60;). | [optional] 
**role_arn** | **str** | The ARN of the IAM role that Nylas assumes to publish messages to the SNS topic. | [optional] 
**status** | **str** | The new status of the channel. Use this to restart a channel that you manually paused, or that was automatically paused due to deliverability issues. | [optional] 
**notification_email_addresses** | **List[str]** | The email addresses that Nylas notifies if there are errors or deliverability problems. See the [rate limit documentation](/docs/dev-guide/best-practices/rate-limits/) for details. | [optional] 
**compressed_delivery** | **bool** | If &#x60;true&#x60;, Nylas gzip-compresses and then base64-encodes notification payloads before delivering them. Nylas adds a &#x60;content_encoding: gzip+base64&#x60; message attribute to the SNS message. To decode, base64-decode the message body, then gzip-decompress. | [optional] 

## Example

```python
from nylas_python_sdk.models.put_sns_by_id_request import PutSnsByIdRequest

# TODO update the JSON string below
json = "{}"
# create an instance of PutSnsByIdRequest from a JSON string
put_sns_by_id_request_instance = PutSnsByIdRequest.from_json(json)
# print the JSON string representation of the object
print(PutSnsByIdRequest.to_json())

# convert the object into a dict
put_sns_by_id_request_dict = put_sns_by_id_request_instance.to_dict()
# create an instance of PutSnsByIdRequest from a dict
put_sns_by_id_request_from_dict = PutSnsByIdRequest.from_dict(put_sns_by_id_request_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


