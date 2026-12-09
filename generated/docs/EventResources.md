# EventResources

Resources are physical locations or equipment that can be reserved for events, and which are tracked using an email address with an associated calendar.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**email** | **str** | The resource&#39;s email address. | 
**name** | **str** | The resource&#39;s full name. | [optional] 

## Example

```python
from nylas_python_sdk.models.event_resources import EventResources

# TODO update the JSON string below
json = "{}"
# create an instance of EventResources from a JSON string
event_resources_instance = EventResources.from_json(json)
# print the JSON string representation of the object
print(EventResources.to_json())

# convert the object into a dict
event_resources_dict = event_resources_instance.to_dict()
# create an instance of EventResources from a dict
event_resources_from_dict = EventResources.from_dict(event_resources_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


