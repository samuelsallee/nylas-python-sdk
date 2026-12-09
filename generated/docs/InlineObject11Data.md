# InlineObject11Data


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**id** | **str** | A unique identifier for the webhook destination. | [optional] 
**description** | **str** | A human-readable description of the webhook destination. | [optional] 
**type** | **str** | The type of notification destination. For webhook destinations, this is always &#x60;webhook&#x60;. | [optional] 
**trigger_types** | **List[str]** | The event that triggers the notification. See the [notification schemas](/docs/reference/notifications/) for details about each trigger type.  See the [Grants](/docs/reference/api/manage-grants/), [Calendar](/docs/reference/api/calendar/), [Events](/docs/reference/api/events/), and [Messages](/docs/reference/api/messages/) references for information on how to trigger each event type. | [optional] 
**webhook_url** | **str** | The URL to send webhooks to. | [optional] 
**webhook_secret** | **str** | A secret value used to encode the &#x60;x-nylas-signature&#x60; header on webhook requests. | [optional] 
**status** | **str** | The status of the new destination. This will always be \&quot;active\&quot; if Nylas successfully created the destination. If you need to pause the destination, use the [Update webhook destination](#put-/v3/webhooks/-id-) method to change the status to &#x60;pause&#x60;. | [optional] 
**notification_email_addresses** | **List[str]** | The email addresses that Nylas notifies when a webhook is down for a while. See [Failing and failed webhooks](/docs/v3/notifications/#failing-and-failed-webhooks) for details. | [optional] 
**compressed_delivery** | **bool** | If &#x60;true&#x60;, Nylas compresses notification payloads using gzip before delivering them. | [optional] 
**status_updated_at** | **int** | The time the &#x60;status&#x60; field was last updated, represented as a Unix timestamp in seconds. | [optional] 
**created_at** | **int** | The time the webhook destination was created, represented as a Unix timestamp in seconds. | [optional] 
**updated_at** | **int** | The time the webhook destination was last updated, represented as a Unix timestamp in seconds. | [optional] 

## Example

```python
from nylas_python_sdk.models.inline_object11_data import InlineObject11Data

# TODO update the JSON string below
json = "{}"
# create an instance of InlineObject11Data from a JSON string
inline_object11_data_instance = InlineObject11Data.from_json(json)
# print the JSON string representation of the object
print(InlineObject11Data.to_json())

# convert the object into a dict
inline_object11_data_dict = inline_object11_data_instance.to_dict()
# create an instance of InlineObject11Data from a dict
inline_object11_data_from_dict = InlineObject11Data.from_dict(inline_object11_data_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


