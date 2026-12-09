# TrackingMessageTracking

Which kinds of tracking were turned on when the message was sent.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**opens** | **bool** | Whether open tracking was on. | [optional] 
**links** | **bool** | Whether link click tracking was on. | [optional] 

## Example

```python
from nylas_python_sdk.models.tracking_message_tracking import TrackingMessageTracking

# TODO update the JSON string below
json = "{}"
# create an instance of TrackingMessageTracking from a JSON string
tracking_message_tracking_instance = TrackingMessageTracking.from_json(json)
# print the JSON string representation of the object
print(TrackingMessageTracking.to_json())

# convert the object into a dict
tracking_message_tracking_dict = tracking_message_tracking_instance.to_dict()
# create an instance of TrackingMessageTracking from a dict
tracking_message_tracking_from_dict = TrackingMessageTracking.from_dict(tracking_message_tracking_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


