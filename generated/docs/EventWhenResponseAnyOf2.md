# EventWhenResponseAnyOf2


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**start_date** | **str** | The event&#39;s start date, in [ISO 8601 format](https://en.wikipedia.org/wiki/ISO_8601#Calendar_dates). | [optional] 
**end_date** | **str** | The event&#39;s end date (inclusive), in [ISO 8601 format](https://en.wikipedia.org/wiki/ISO_8601#Calendar_dates). | [optional] 
**object** | **str** | The type of the &#x60;when&#x60; object. | [optional] 

## Example

```python
from nylas_python_sdk.models.event_when_response_any_of2 import EventWhenResponseAnyOf2

# TODO update the JSON string below
json = "{}"
# create an instance of EventWhenResponseAnyOf2 from a JSON string
event_when_response_any_of2_instance = EventWhenResponseAnyOf2.from_json(json)
# print the JSON string representation of the object
print(EventWhenResponseAnyOf2.to_json())

# convert the object into a dict
event_when_response_any_of2_dict = event_when_response_any_of2_instance.to_dict()
# create an instance of EventWhenResponseAnyOf2 from a dict
event_when_response_any_of2_from_dict = EventWhenResponseAnyOf2.from_dict(event_when_response_any_of2_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


