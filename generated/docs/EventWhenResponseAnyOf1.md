# EventWhenResponseAnyOf1


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**var_date** | **str** | The date of the event, in [ISO 8601 format](https://en.wikipedia.org/wiki/ISO_8601#Calendar_dates). | [optional] 
**object** | **str** | The type of the &#x60;when&#x60; object. | [optional] 

## Example

```python
from nylas_python_sdk.models.event_when_response_any_of1 import EventWhenResponseAnyOf1

# TODO update the JSON string below
json = "{}"
# create an instance of EventWhenResponseAnyOf1 from a JSON string
event_when_response_any_of1_instance = EventWhenResponseAnyOf1.from_json(json)
# print the JSON string representation of the object
print(EventWhenResponseAnyOf1.to_json())

# convert the object into a dict
event_when_response_any_of1_dict = event_when_response_any_of1_instance.to_dict()
# create an instance of EventWhenResponseAnyOf1 from a dict
event_when_response_any_of1_from_dict = EventWhenResponseAnyOf1.from_dict(event_when_response_any_of1_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


