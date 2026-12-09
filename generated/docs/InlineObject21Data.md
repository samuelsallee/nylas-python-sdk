# InlineObject21Data


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**id** | **str** | A unique identifier for the Pub/Sub notification channel. | [optional] 
**description** | **str** | A human-readable description of the Pub/Sub notification channel. | [optional] 
**type** | **str** | The type of notification destination. For Pub/Sub channels, this is always &#x60;pubsub&#x60;. | [optional] 
**trigger_types** | **List[str]** | The event that triggers the notification. See the [notification schemas](/docs/reference/notifications/) for details about each trigger type.  See the [Grants](/docs/reference/api/manage-grants/), [Calendar](/docs/reference/api/calendar/), [Events](/docs/reference/api/events/), and [Messages](/docs/reference/api/messages/) references for information on how to trigger each event type. | [optional] 
**topic** | **str** | The Google Pub/Sub topic that Nylas sends notifications to. | [optional] 
**status** | **str** | The status of the Pub/Sub channel. When you first create a new channel, Nylas sets it to \&quot;active\&quot;. | [optional] 
**notification_email_addresses** | **List[str]** | The email addresses that Nylas notifies if delivery to the Pub/Sub channel fails. | [optional] 
**compressed_delivery** | **bool** | If &#x60;true&#x60;, Nylas compresses notification payloads using gzip before delivering them. | [optional] 
**status_updated_at** | **int** | The time the &#x60;status&#x60; field was last updated, represented as a Unix timestamp in seconds. | [optional] 
**created_at** | **int** | The time the Pub/Sub channel was created, represented as a Unix timestamp in seconds. | [optional] 
**updated_at** | **int** | The time the Pub/Sub channel was last updated, represented as a Unix timestamp in seconds. | [optional] 

## Example

```python
from nylas_python_sdk.models.inline_object21_data import InlineObject21Data

# TODO update the JSON string below
json = "{}"
# create an instance of InlineObject21Data from a JSON string
inline_object21_data_instance = InlineObject21Data.from_json(json)
# print the JSON string representation of the object
print(InlineObject21Data.to_json())

# convert the object into a dict
inline_object21_data_dict = inline_object21_data_instance.to_dict()
# create an instance of InlineObject21Data from a dict
inline_object21_data_from_dict = InlineObject21Data.from_dict(inline_object21_data_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


