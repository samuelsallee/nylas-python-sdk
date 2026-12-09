# InlineObject7DataInner


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**id** | **str** | A unique identifier for the webhook destination. | [optional] 
**description** | **str** | A human-readable description of the webhook destination. | [optional] 
**type** | **str** | The type of notification destination. For webhook destinations, this is always &#x60;webhook&#x60;. | [optional] 
**trigger_types** | **List[str]** | The event that triggers the notification. See the [notification schemas](/docs/reference/notifications/) for details about each trigger type.  See the [Grants](/docs/reference/api/manage-grants/), [Calendar](/docs/reference/api/calendar/), [Events](/docs/reference/api/events/), and [Messages](/docs/reference/api/messages/) references for information on how to trigger each event type. | [optional] 
**webhook_url** | **str** | The URL to send webhooks to. | [optional] 
**status** | **str** | The status of the new destination. | [optional] 
**notification_email_addresses** | **List[str]** | The email addresses that Nylas notifies when a webhook is down for a while. See [Failing and failed webhooks](/docs/v3/notifications/#failing-and-failed-webhooks) for details. | [optional] 
**compressed_delivery** | **bool** | If &#x60;true&#x60;, Nylas compresses notification payloads using gzip before delivering them. | [optional] 
**status_updated_at** | **int** | The time the &#x60;status&#x60; field was last updated, represented as a Unix timestamp in seconds. | [optional] 
**created_at** | **int** | The time the webhook destination was created, represented as a Unix timestamp in seconds. | [optional] 
**updated_at** | **int** | The time the webhook destination was last updated, represented as a Unix timestamp in seconds. | [optional] 

## Example

```python
from nylas_python_sdk.models.inline_object7_data_inner import InlineObject7DataInner

# TODO update the JSON string below
json = "{}"
# create an instance of InlineObject7DataInner from a JSON string
inline_object7_data_inner_instance = InlineObject7DataInner.from_json(json)
# print the JSON string representation of the object
print(InlineObject7DataInner.to_json())

# convert the object into a dict
inline_object7_data_inner_dict = inline_object7_data_inner_instance.to_dict()
# create an instance of InlineObject7DataInner from a dict
inline_object7_data_inner_from_dict = InlineObject7DataInner.from_dict(inline_object7_data_inner_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


