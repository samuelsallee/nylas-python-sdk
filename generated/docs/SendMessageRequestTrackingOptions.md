# SendMessageRequestTrackingOptions

Tracking settings for the message. See [Track messages](/docs/v3/email/message-tracking/).

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**opens** | **bool** | When &#x60;true&#x60;, enables [message open tracking](/docs/v3/email/message-tracking/#message-open-tracking) on the message. Nylas generates a [&#x60;message.opened&#x60; webhook notification](/docs/reference/notifications/#message-opened-notifications) when a participant first opens the message. | [optional] [default to False]
**thread_replies** | **bool** | When &#x60;true&#x60;, enables [thread replied tracking](/docs/v3/email/message-tracking/#thread-replied-tracking) on the message. Nylas generates a [&#x60;thread.replied&#x60; webhook notification](/docs/reference/notifications/#thread-replied-notifications) when a participant replies to the thread. | [optional] [default to False]
**links** | **bool** | When &#x60;true&#x60;, enables [link clicked tracking](/docs/v3/email/message-tracking/#link-clicked-tracking) on the message. Nylas generates a [&#x60;message.link_clicked&#x60; webhook notification](/docs/reference/notifications/#link-clicked-notifications) when a participant clicks a link in the message. | [optional] [default to False]
**label** | **str** | A brief description of the message, why it&#39;s being tracked, or the tracking options enabled. | [optional] 
**domain_name** | **str** | The custom hostname to use for link click and message open tracking. The hostname must be registered to the authenticated organization in the [Nylas Dashboard](https://dashboard.nylas.com/organization/domains?tab&#x3D;hosted-auth) and have an active certificate.  Custom tracking hostnames are available on select plans. Contact your Nylas account representative or the [Nylas Sales team](https://www.nylas.com/contact-sales/) to enable this feature for your organization.  Nylas trims surrounding whitespace, removes one trailing dot, and converts ASCII letters to lowercase before looking up the hostname. Provide an ASCII fully qualified hostname without a URL scheme, path, port, or wildcard.  You must enable &#x60;links&#x60;, &#x60;opens&#x60;, or both when you provide this field. A custom tracking hostname does not support &#x60;thread_replies&#x60; by itself. If you omit this field, Nylas uses its regional tracking hostname. Invalid, inactive, blocked, deleted, and unowned hostnames return the same generic &#x60;400&#x60; response. If Nylas cannot complete the explicit ownership and certificate lookup, it returns a &#x60;5xx&#x60; response without falling back to a Nylas hostname. | [optional] 

## Example

```python
from nylas_python_sdk.models.send_message_request_tracking_options import SendMessageRequestTrackingOptions

# TODO update the JSON string below
json = "{}"
# create an instance of SendMessageRequestTrackingOptions from a JSON string
send_message_request_tracking_options_instance = SendMessageRequestTrackingOptions.from_json(json)
# print the JSON string representation of the object
print(SendMessageRequestTrackingOptions.to_json())

# convert the object into a dict
send_message_request_tracking_options_dict = send_message_request_tracking_options_instance.to_dict()
# create an instance of SendMessageRequestTrackingOptions from a dict
send_message_request_tracking_options_from_dict = SendMessageRequestTrackingOptions.from_dict(send_message_request_tracking_options_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


