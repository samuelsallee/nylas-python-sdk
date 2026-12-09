# AmazonSnsInputPayload


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**description** | **str** | A human-readable description of the Amazon SNS channel. | [optional] 
**trigger_types** | **List[str]** | The event that triggers the notification. See the [notification schemas](/docs/reference/notifications/) for details about each trigger type.  See the [Grants](/docs/reference/api/manage-grants/), [Calendar](/docs/reference/api/calendar/), [Events](/docs/reference/api/events/), and [Messages](/docs/reference/api/messages/) references for information on how to trigger each event type. | [optional] 
**topic** | **str** | The Amazon SNS topic ARN that Nylas sends notifications to. Must start with &#x60;arn:aws:sns:&#x60;. Must be a standard topic. Nylas rejects FIFO topics (ARNs that end in &#x60;.fifo&#x60;). | 
**role_arn** | **str** | The ARN of the IAM role that Nylas assumes to publish messages to the SNS topic. Must match &#x60;arn:aws:iam::&lt;account-id&gt;:role/&lt;role-name&gt;&#x60;. | 
**notification_email_addresses** | **List[str]** | The email addresses that Nylas notifies if delivery to the Amazon SNS channel fails. | [optional] 
**compressed_delivery** | **bool** | If &#x60;true&#x60;, Nylas gzip-compresses and then base64-encodes notification payloads before delivering them. Nylas adds a &#x60;content_encoding: gzip+base64&#x60; message attribute to the SNS message. To decode, base64-decode the message body, then gzip-decompress. Default is &#x60;false&#x60;. | [optional] [default to False]

## Example

```python
from nylas_python_sdk.models.amazon_sns_input_payload import AmazonSnsInputPayload

# TODO update the JSON string below
json = "{}"
# create an instance of AmazonSnsInputPayload from a JSON string
amazon_sns_input_payload_instance = AmazonSnsInputPayload.from_json(json)
# print the JSON string representation of the object
print(AmazonSnsInputPayload.to_json())

# convert the object into a dict
amazon_sns_input_payload_dict = amazon_sns_input_payload_instance.to_dict()
# create an instance of AmazonSnsInputPayload from a dict
amazon_sns_input_payload_from_dict = AmazonSnsInputPayload.from_dict(amazon_sns_input_payload_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


