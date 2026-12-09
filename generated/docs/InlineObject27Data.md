# InlineObject27Data


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**id** | **str** | A unique identifier for the Amazon SNS notification channel. | [optional] 
**description** | **str** | A human-readable description of the Amazon SNS notification channel. | [optional] 
**type** | **str** | The type of notification destination. For Amazon SNS channels, this is always &#x60;sns&#x60;. | [optional] 
**trigger_types** | **List[str]** | The event that triggers the notification. See the [notification schemas](/docs/reference/notifications/) for details about each trigger type.  See the [Grants](/docs/reference/api/manage-grants/), [Calendar](/docs/reference/api/calendar/), [Events](/docs/reference/api/events/), and [Messages](/docs/reference/api/messages/) references for information on how to trigger each event type. | [optional] 
**topic** | **str** | The Amazon SNS topic ARN that Nylas sends notifications to. | [optional] 
**role_arn** | **str** | The ARN of the IAM role that Nylas assumes to publish messages to the SNS topic. | [optional] 
**status** | **str** | The status of the Amazon SNS channel. When you first create a new channel, Nylas sets it to \&quot;active\&quot;. | [optional] 
**notification_email_addresses** | **List[str]** | The email addresses that Nylas notifies if delivery to the Amazon SNS channel fails. | [optional] 
**compressed_delivery** | **bool** | If &#x60;true&#x60;, Nylas gzip-compresses and then base64-encodes notification payloads before delivering them. | [optional] 
**status_updated_at** | **int** | The time the &#x60;status&#x60; field was last updated, represented as a Unix timestamp in seconds. | [optional] 
**created_at** | **int** | The time the Amazon SNS channel was created, represented as a Unix timestamp in seconds. | [optional] 
**updated_at** | **int** | The time the Amazon SNS channel was last updated, represented as a Unix timestamp in seconds. | [optional] 

## Example

```python
from nylas_python_sdk.models.inline_object27_data import InlineObject27Data

# TODO update the JSON string below
json = "{}"
# create an instance of InlineObject27Data from a JSON string
inline_object27_data_instance = InlineObject27Data.from_json(json)
# print the JSON string representation of the object
print(InlineObject27Data.to_json())

# convert the object into a dict
inline_object27_data_dict = inline_object27_data_instance.to_dict()
# create an instance of InlineObject27Data from a dict
inline_object27_data_from_dict = InlineObject27Data.from_dict(inline_object27_data_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


