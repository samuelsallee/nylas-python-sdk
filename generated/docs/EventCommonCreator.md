# EventCommonCreator

An object that contains information about the user who created the event. Not all providers return this field.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**name** | **str** | The creator&#39;s full name. | [optional] 
**email** | **str** | The creator&#39;s email address. | [optional] 

## Example

```python
from nylas_python_sdk.models.event_common_creator import EventCommonCreator

# TODO update the JSON string below
json = "{}"
# create an instance of EventCommonCreator from a JSON string
event_common_creator_instance = EventCommonCreator.from_json(json)
# print the JSON string representation of the object
print(EventCommonCreator.to_json())

# convert the object into a dict
event_common_creator_dict = event_common_creator_instance.to_dict()
# create an instance of EventCommonCreator from a dict
event_common_creator_from_dict = EventCommonCreator.from_dict(event_common_creator_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


