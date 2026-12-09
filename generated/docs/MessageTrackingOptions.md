# MessageTrackingOptions

Tracking options for the message.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**opens** | **bool** | When &#x60;true&#x60;, shows that message open tracking is enabled. | [optional] 
**thread_replies** | **bool** | When &#x60;true&#x60;, shows that thread replied tracking is enabled. | [optional] 
**links** | **bool** | When &#x60;true&#x60;, shows that link clicked tracking is enabled. | [optional] 
**label** | **str** | A label describing the message tracking purpose. | [optional] 

## Example

```python
from nylas_python_sdk.models.message_tracking_options import MessageTrackingOptions

# TODO update the JSON string below
json = "{}"
# create an instance of MessageTrackingOptions from a JSON string
message_tracking_options_instance = MessageTrackingOptions.from_json(json)
# print the JSON string representation of the object
print(MessageTrackingOptions.to_json())

# convert the object into a dict
message_tracking_options_dict = message_tracking_options_instance.to_dict()
# create an instance of MessageTrackingOptions from a dict
message_tracking_options_from_dict = MessageTrackingOptions.from_dict(message_tracking_options_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


